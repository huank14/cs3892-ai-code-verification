"""Recheck the 24 frozen reference candidates. Run from fm with .venv/bin/python -m keyu.final_audit."""
import argparse
import ast
import copy
import hashlib
import inspect
import json
import sys
import tempfile
import types
from pathlib import Path

from keyu.final_cases import BAD_INPUTS, CASES
from pipeline import compose, worker

FM = Path(__file__).resolve().parents[1]
IDS = (3, 5, 7, 9, 14, 16, 18, 26, 27, 29, 33, 34, 37, 43, 47, 51, 54, 57, 58, 62, 68, 87, 90, 120)
PILOT = {0, 6, 8, 12, 28, 40}


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def short_repr(value):
    text = repr(value)
    return text if len(text) <= 320 else text[:145] + ' ... ' + text[-145:]


def identical_value(actual, expected):
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, (list, tuple)):
        return len(actual) == len(expected) and all(identical_value(a, b) for a, b in zip(actual, expected))
    return actual == expected


def accepted(out):
    return (out['pre_holds'] and 'return_repr' in out and not out['violated_lines']
            and not out['contract_error_lines'])


def evaluated(clauses, bindings):
    return [bool(clause.evaluate(bindings)) for clause in clauses]


def parse_source(path, name):
    return getattr(worker.load(str(path), '_final_' + path.stem), name)


def load_composed(path, entry, temp, contract, bound):
    source = compose.compose(path, contract, use_contract_signature=True, extra_pre=bound)
    temp.write_text(source, encoding='utf-8')
    compile(source, str(temp), 'exec')
    fn = parse_source(temp, entry)
    cond = worker.conditions_of(fn)
    description = worker.describe(cond)
    if description['syntax_errors'] or len(cond.pre) != 1 + len(bound) or len(cond.post) != 1:
        raise ValueError(f'{entry}: {description}')
    return fn, cond


def official_inputs(folder, entry, reference, number):
    calls = []
    def recorder(*args, **kwargs):
        calls.append((copy.deepcopy(args), copy.deepcopy(kwargs)))
        return reference(*args, **kwargs)
    # /33 compares its first three outputs to sort_third(...) in the test namespace.
    env = {entry: reference} if number == 33 else {}
    tests = folder / 'tests.py'
    exec(compile(tests.read_text(), str(tests), 'exec'), env)
    env['check'](recorder)
    return calls


def median_limit_probes(domain, signature, conditions, canonical):
    rows = []
    for digits, mean_fits in ((308, True), (400, False)):
        value = 10 ** digits
        args = ([value, value],)
        bound = signature.bind(*args).arguments
        pre = evaluated(conditions.pre, bound)
        out = worker.check_input(canonical, conditions, copy.deepcopy(args), {})
        returns_float = None
        if mean_fits:
            bindings = dict(bound, __old__=types.SimpleNamespace(**copy.deepcopy(bound)), __return__=float(value))
            returns_float = all(evaluated(conditions.post, bindings))
        rows.append({'call': f'median([10**{digits}, 10**{digits}])', 'frozen_domain': domain(*args),
                     'pre': pre, 'within_size_bound': True, 'finite_mean_representable': mean_fits,
                     'representable_midpoint_satisfies_post': returns_float,
                     'canonical_exception': out.get('raised'), 'expected_diagnostic_reproduced':
                     out.get('raised', '').startswith('OverflowError') and all(pre) and domain(*args)
                     and (returns_float is True if mean_fits else True)})
    return rows


def audit_task(number, work):
    folder = FM / 'tasks' / f'HumanEval_{number}'
    meta = json.loads((folder / 'task.json').read_text())
    entry, bounds = meta['entry_point'], meta['analysis_bound']
    src, ref = folder / 'human_contract.py', folder / 'reference.py'
    stub = parse_source(src, entry)
    reference = parse_source(ref, entry)
    domain = parse_source(folder / 'input_domain.py', 'in_domain')
    signature = inspect.signature(stub)
    contract = compose.load_contract(src, entry, 'human', meta['task_id'])
    temp = work / f'check_{number}.py'
    bounded_fn, bounded_conditions = load_composed(ref, entry, temp, contract, bounds)
    fn, conditions = load_composed(ref, entry, work / f'plain_{number}.py', contract, [])
    frozen = ast.parse((folder / 'input_domain.py').read_text())
    domain_expr = next(n for n in frozen.body if isinstance(n, ast.FunctionDef) and n.name == 'in_domain').body[0].value
    canonical_pre = ast.dump(domain_expr) == ast.dump(ast.parse(conditions.pre[0].expr_source, mode='eval').body)
    input_helpers = {n.name: ast.dump(n) for n in frozen.body if isinstance(n, ast.FunctionDef) and n.name != 'in_domain'}
    stub_helpers = {n.name: ast.dump(n) for n in ast.parse(src.read_text()).body if isinstance(n, ast.FunctionDef)}
    helper_names = {n.id for n in ast.walk(ast.parse(src.read_text())) if isinstance(n, ast.Name) and n.id.startswith('_spec_')}
    for condition in (*conditions.pre, *conditions.post):
        helper_names.update(n.id for n in ast.walk(ast.parse(condition.expr_source, mode='eval'))
                            if isinstance(n, ast.Name) and n.id.startswith('_spec_'))
    static = {'module_compiles': True, 'pre_clauses': len(conditions.pre), 'post_clauses': len(conditions.post),
              'bounded_pre_clauses': len(bounded_conditions.pre), 'domain_ast_equal': canonical_pre,
              'domain_helpers_equal': all(stub_helpers.get(name) == expr for name, expr in input_helpers.items()),
              'helpers_resolve': all(callable(fn.__globals__.get(name)) for name in helper_names),
              'required_annotations': all(p.annotation is not inspect.Parameter.empty for p in signature.parameters.values())
              and signature.return_annotation is not inspect.Signature.empty,
              'same_parameters': list(signature.parameters) == list(inspect.signature(reference).parameters),
              'signature_injected': signature == inspect.signature(fn) == inspect.signature(bounded_fn),
              'bounds_match_task_json': [c.expr_source for c in bounded_conditions.pre[:-1]] == bounds,
              'prepended_bounds_only': bounded_conditions.pre[-1].expr_source == conditions.pre[0].expr_source}
    source_hashes = {name: file_hash(folder / name) for name in
                     ('task.json', 'input_domain.py', 'input_domain.md', 'reference.py', 'tests.py', 'human_contract.py')}
    official = []
    for args, kwargs in official_inputs(folder, entry, reference, number):
        out = worker.check_input(fn, conditions, copy.deepcopy(args), copy.deepcopy(kwargs))
        official.append({'args': short_repr(args), 'kwargs': short_repr(kwargs), 'in_domain': domain(*args, **kwargs),
                         'pre': out['pre_holds'], 'return': out.get('return_repr'), 'passed': accepted(out)})
    edges, wrong, illegal = [], [], []
    for args, expected, wrong_values in CASES[number]:
        out = worker.check_input(fn, conditions, copy.deepcopy(args), {})
        value = reference(*copy.deepcopy(args))
        edges.append({'args': short_repr(args), 'expected': short_repr(expected), 'actual': short_repr(value),
                      'passed': domain(*args) and accepted(out) and identical_value(value, expected)})
        bound = signature.bind(*args).arguments
        for v in wrong_values:
            bindings = dict(bound, __old__=types.SimpleNamespace(**copy.deepcopy(bound)), __return__=v)
            wrong.append({'args': short_repr(args), 'wrong': short_repr(v), 'rejected': not all(evaluated(conditions.post, bindings))})
    for args in BAD_INPUTS[number]:
        frozen_value = domain(*args)
        pre = evaluated(conditions.pre, signature.bind(*args).arguments)
        illegal.append({'args': short_repr(args), 'domain': frozen_value, 'pre': pre,
                        'rejected': frozen_value is False and not all(pre)})
    if number == 33:
        data = [1, 2]
        bindings = dict(l=data, __old__=types.SimpleNamespace(l=data.copy()), __return__=data)
        wrong.append({'args': '([1, 2],)', 'wrong': 'same input list object',
                      'rejected': not all(evaluated(conditions.post, bindings))})
    if number == 120:
        bindings = dict(arr=[99, 99], k=1, __old__=types.SimpleNamespace(arr=[1, 2], k=1), __return__=[99])
        wrong.append({'args': '([1, 2], 1)', 'wrong': 'overwrite arr with [99, 99] and return [99]',
                      'rejected': not all(evaluated(conditions.post, bindings))})
    mutants = []
    for m in json.loads((folder / 'mutants/manifest.json').read_text()):
        args = m['witness']['args']
        path = folder / 'mutants' / m['file']
        mod = work / f"mutant_{number}_{m['id']}"
        _, bounded_mut = load_composed(path, entry, mod.with_suffix('.bounded.py'), contract, bounds)
        impl, mut_conditions = load_composed(path, entry, mod.with_suffix('.py'), contract, [])
        within_bound = all(evaluated(bounded_mut.pre, signature.bind(*args).arguments))
        good = worker.check_input(fn, conditions, copy.deepcopy(args), {})
        bad = worker.check_input(impl, mut_conditions, copy.deepcopy(args), {})
        discriminator = bool(bad.get('violated_lines') or 'raised' in bad)
        mutants.append({'id': m['id'], 'args': args, 'within_bound': within_bound, 'in_domain': domain(*args),
                        'bounded_and_plain_composed': True, 'reference': good.get('return_repr'),
                        'reference_passed': accepted(good), 'mutant': bad.get('return_repr', bad.get('raised')),
                        'mutant_violations': bad.get('violated_lines', []), 'mutant_exception': bad.get('raised'),
                        'mutant_contract_errors': bad.get('contract_error_lines', []),
                        'discriminating': bool(domain(*args) and accepted(good) and bad['pre_holds']
                                               and not bad.get('contract_error_lines') and discriminator)})
    probes = median_limit_probes(domain, signature, conditions, fn) if number == 47 else []
    return {'entry': entry, 'hashes': source_hashes, 'static': static,
            'official': official, 'edge': edges, 'illegal': illegal, 'wrong': wrong, 'mutants': mutants,
            'known_domain_exceptions': probes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path('results/keyu-final-audit/audit.json'))
    args = parser.parse_args()
    sources = json.loads((FM.parent / 'ai/tasks/final-v2-manifest.json').read_text())
    inventory = {int(t['task_id'].split('/')[1]) for t in sources['tasks']}
    found = {int(p.parent.name.split('_')[1]) for p in (FM / 'tasks').glob('HumanEval_*/human_contract.py')}
    dirs = {int(p.name.split('_')[1]) for p in (FM / 'tasks').glob('HumanEval_*') if p.is_dir()}
    if not inventory == found == dirs == set(IDS) | PILOT:
        raise ValueError(f'Task inventory mismatch: {inventory}, {found}, {dirs}')
    new_set = {int(t['task_id'].split('/')[1]) for t in sources['tasks'] if t['split'] != 'development'}
    if new_set != set(IDS):
        raise ValueError(f'Final task split mismatch: {new_set}')
    with tempfile.TemporaryDirectory() as td:
        rows = {i: audit_task(i, Path(td)) for i in IDS}
    verdicts = {'static': ('static', None), 'official': ('official', 'passed'),
                'edge': ('edge', 'passed'), 'illegal': ('illegal', 'rejected'), 'wrong': ('wrong', 'rejected'),
                'mutants': ('mutants', 'discriminating'), 'median_probes': ('known_domain_exceptions', 'expected_diagnostic_reproduced')}
    counts = {}
    for name, (key, flag) in verdicts.items():
        results = [all(r[key].values()) for r in rows.values()] if flag is None else [
            case[flag] for r in rows.values() for case in r[key]]
        counts[name] = {'passed': sum(bool(v) for v in results), 'total': len(results)}
    output = {'tasks': sorted(inventory), 'milestone_ids': sorted(PILOT), 'additional_ids': list(IDS),
              'all_fixture_mutant_count': sum(len(json.loads(p.read_text())) for p in
                                              (FM / 'tasks').glob('HumanEval_*/mutants/manifest.json')),
              'counts': counts, 'by_task': rows}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, indent=2, ensure_ascii=True) + '\n')
    print(json.dumps(counts))
    return int(any(v['passed'] != v['total'] for v in counts.values()))


if __name__ == '__main__':
    sys.exit(main())
