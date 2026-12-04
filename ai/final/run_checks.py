"""Run HumanEval tests and concrete reference probes in Linux bubblewrap."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


def box(in_files, command):
    return ['bwrap', '--unshare-all', '--clearenv', '--new-session', '--die-with-parent',
            '--cap-drop', 'ALL', '--ro-bind', '/usr', '/usr', '--ro-bind', '/lib', '/lib',
            '--ro-bind', '/lib64', '/lib64', '--dev', '/dev', '--proc', '/proc',
            '--ro-bind', str(in_files), '/sample', '--chdir', '/sample', '--',
            '/usr/bin/python3', '-I', '-B', *command]


def smoke_test():
    witness = '''
import errno, os
from pathlib import Path
assert not Path('/home/jiahao').exists()
assert set(os.environ) <= {'LC_CTYPE', 'PWD'}, sorted(os.environ)
assert len(Path('/proc/net/route').read_text().splitlines()) == 1
try:
    Path('/sample/should-not-exist').write_text('check')
except OSError as error:
    assert error.errno in (errno.EROFS, errno.EACCES), error
else:
    raise AssertionError('sample mount was writable')
print('isolation checked: no host home, no environment, no route, read-only sample directory')
'''
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(box(Path(tmp), ['-c', witness]), check=True, timeout=10)


def test(row, task):
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        shutil.copyfile(row['repository_source'], directory / 'candidate.py')
        shutil.copyfile(Path(__file__).with_name('check_sample.py'), directory / 'check_sample.py')
        (directory / 'reference.py').write_text(task['prompt'] + task['canonical_solution'])
        inputs = dict(task, contract={k: row.get(k) for k in ('preconditions', 'postconditions', 'contract_parser_status')})
        (directory / 'task.json').write_text(json.dumps(inputs))
        try:
            done = subprocess.run(box(directory, ['/sample/check_sample.py', '/sample']),
                                  capture_output=True, text=True, errors='replace', timeout=12)
        except subprocess.TimeoutExpired:
            result = {'implementation_status': 'audit_timeout'}
        else:
            if done.returncode == 0:
                try:
                    result = json.loads(done.stdout.splitlines()[-1])
                except (IndexError, ValueError):
                    result = {'implementation_status': 'audit_error', 'audit_error': 'missing worker JSON'}
            else:
                result = {'implementation_status': 'audit_error', 'audit_error': done.stderr[-900:]}
        return row['sample_id'], dict(result, source_text_sha256=row['source_text_sha256'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--smoke-only', action='store_true')
    parser.add_argument('--output', type=Path, default=Path('ai/final/results/checks.json'))
    args = parser.parse_args()
    smoke_test()
    if args.smoke_only:
        return
    tasks = {r['task_id']: r for r in map(json.loads, gzip.open('ai/data/eval-only-human-eval-final-v2.jsonl.gz', 'rt'))}
    rows = json.loads(Path('ai/final/results/samples.json').read_text())
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = dict(pool.map(lambda row: test(row, tasks[row['task_id']]), rows))
    args.output.write_text(json.dumps(results, indent=2) + '\n')
    print(f'{len(results)} isolated checks recorded')


if __name__ == '__main__':
    main()
