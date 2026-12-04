"""Audit every planned attempt and emit a separate FM-compatible source index."""
import argparse
import ast
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys

from crosshair.condition_parser import compile_expr, parse_sections

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate import extract, write_json


def normalize(text):
    closed = re.fullmatch(r'\s*```(?:python|py)\s*\n(.*?)```\s*', text, re.S)
    if closed:
        return closed[1], 'remove surrounding fence'
    recovered = re.fullmatch(r'\s*```(?:python|py)\s*\n(.*)', text, re.S)
    if recovered and '```' not in recovered[1]:
        return recovered[1], 'remove opening fence; closing fence absent'
    return None, None


def parse_contract(code, entry_point):
    """Use CrossHair's PEP 316 section parser and expression compiler without importing the candidate."""
    tree = ast.parse(code)
    target = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == entry_point)
    lines = []
    if ast.get_docstring(target, clean=False) is not None:
        literal = target.body[0]
        for lineno, line in enumerate(code.splitlines()[literal.lineno - 1:literal.end_lineno], literal.lineno):
            if lineno == literal.lineno:
                line = re.sub(r"^\s*r?(?:'''|\"\"\")", '', line)
            if lineno == literal.end_lineno:
                line = re.sub(r"(?:'''|\"\"\")\s*(?:#.*)?$", '', line)
            lines.append((lineno, line))
    parsed = parse_sections(lines, ('pre', 'post'), '<candidate>')
    errors = [{'line': e.line_num, 'message': e.message} for e in parsed.syntax_messages]
    for section in ('pre', 'post'):
        for line, expr in parsed.sections[section]:
            try:
                compile_expr(expr)
            except (SyntaxError, ValueError) as exc:
                errors.append({'line': line, 'message': str(exc)})
    posts = [expr for _, expr in parsed.sections['post']]
    return {'contract_parser_status': 'syntax_error' if errors else 'parsed' if posts else 'missing_postcondition',
            'contract_errors': errors, 'preconditions': [expr for _, expr in parsed.sections['pre']],
            'postconditions': posts}


def audit_run(root, run, dataset, manifest, output):
    definition = json.loads((run / 'manifest.json').read_text())
    task_ids = [t['task_id'] for t in manifest['tasks']]
    if [t['task_id'] for t in definition['tasks']] != task_ids:
        raise ValueError(f'Task manifest mismatch: {run}')
    if definition['repetitions'] != manifest['repetitions']:
        raise ValueError(f'Repetition count mismatch: {run}')
    if hashlib.sha256(definition['prompt_template'].encode()).hexdigest() != manifest['prompt_sha256']:
        raise ValueError(f'Prompt mismatch: {run}')
    model = definition['config']['model']
    tag = 'qwen-v2' if model.startswith('Qwen/') else 'deepseek-v2'
    splits = {t['task_id']: t['split'] for t in manifest['tasks']}
    out = output / tag
    out.mkdir(parents=True, exist_ok=True)
    rows, sources = [], []
    for tid in task_ids:
        for n in range(1, manifest['repetitions'] + 1):
            name = f"{tid.replace('/', '_')}_{n}"
            raw_record = run / f'{name}.json'
            raw_text = run / f'{name}.txt'
            row = dict(model=model, prompt_version='v2', task_id=tid, split=splits[tid], repeat=n,
                       sample_id=f'{tag}/{name}', repository_raw_record=str(raw_record.relative_to(root)))
            rows.append(row)
            if not raw_record.exists():
                row.update(generation_status='not_run', contract_parser_status='not_run')
                continue
            record = json.loads(raw_record.read_text())
            row.update(generation_status=record['status'], finish_reason=record.get('finish_reason'),
                       response_model=record.get('response_model'), usage=record.get('usage'),
                       strict_extraction_status=record.get('extraction', {}).get('status'))
            if record['status'] != 'response_received':
                row['contract_parser_status'] = 'generation_failure'
                continue
            text = raw_text.read_text()
            code, normalization = normalize(text)
            row.update(normalization=normalization,
                       source_text_sha256=hashlib.sha256(text.encode()).hexdigest())
            if code is None:
                row['contract_parser_status'] = 'unsupported_format'
                continue
            structural, _ = extract(f'```python\n{code}\n```', dataset[tid]['entry_point'])
            if structural['status'] in ('syntax_error', 'missing_target'):
                row['contract_parser_status'] = ('python_syntax_error' if structural['status'] == 'syntax_error'
                                                 else 'missing_target')
                row['implementation_status'] = row['contract_parser_status']
                continue
            source = out / f'{name}.py'
            source.write_text(code)
            row['repository_source'] = str(source.relative_to(root))
            row.update(parse_contract(code, dataset[tid]['entry_point']))
            sources.append(row)
    return rows, sources


def summarize(rows):
    return {'planned': len(rows), 'attempted': sum(r['generation_status'] != 'not_run' for r in rows),
            'responses': sum(r['generation_status'] == 'response_received' for r in rows),
            'strict_extracted': sum(r.get('strict_extraction_status') == 'extracted' for r in rows),
            'code_tests_passed': sum(r.get('implementation_tests_pass') is True for r in rows),
            'code_tests_completed': sum(isinstance(r.get('implementation_tests_pass'), bool) for r in rows),
            'contract_parser_status': dict(Counter(r['contract_parser_status'] for r in rows)),
            'response_models': sorted({r['response_model'] for r in rows if r.get('response_model')}),
            'finish_reasons': dict(Counter(str(r.get('finish_reason')) for r in rows)),
            'probe_findings_by_kind': dict(Counter(k for r in rows for k in
                {x['kind'] for x in r.get('reference_probe_findings', [])}))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checks', type=Path, help='Official and finite reference test results from run_checks.py')
    parser.add_argument('runs', nargs='+', type=Path)
    args = parser.parse_args()
    root = Path.cwd()
    dataset = {t['task_id']: t for t in map(json.loads, gzip.open('ai/data/eval-only-human-eval-final-v2.jsonl.gz', 'rt'))}
    manifest = json.loads(Path('ai/tasks/final-v2-manifest.json').read_text())
    output = root / 'ai/final/results'
    all_rows, all_sources = [], []
    for path in args.runs:
        rows, sources = audit_run(root, path.resolve(), dataset, manifest, output)
        all_rows.extend(rows)
        all_sources.extend(sources)
    if len({r['sample_id'] for r in all_rows}) != len(all_rows):
        raise ValueError('Duplicate sample IDs in input runs')
    if args.checks:
        checks = json.loads(args.checks.read_text())
        for row in all_rows:
            if result := checks.get(row['sample_id']):
                if result['source_text_sha256'] != row['source_text_sha256']:
                    raise ValueError(f"Test results do not match source: {row['sample_id']}")
                row.update(result)
    summary = {model: {split: summarize([r for r in all_rows if r['model'] == model and
                    (split == 'all' or r['split'] == split)]) for split in ('all','development','new')}
               for model in sorted({r['model'] for r in all_rows})}
    write_json(output / 'attempts.json', all_rows)
    write_json(output / 'samples.json', all_sources)
    write_json(output / 'summary.json', summary)
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
