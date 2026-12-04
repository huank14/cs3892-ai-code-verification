"""Worker for a single candidate. Run only inside the restricted test process."""
import copy
import importlib.util
import inspect
import json
from pathlib import Path
import resource
import sys


def load_module(name, source):
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def collect_inputs(check, reference):
    cases = []

    def capture(*args, **kwargs):
        cases.append((copy.deepcopy(args), copy.deepcopy(kwargs)))
        return reference(*args, **kwargs)

    check(capture)
    return cases


def audit(directory):
    task = json.loads((directory / 'task.json').read_text())
    candidate = getattr(load_module('candidate', directory / 'candidate.py'), task['entry_point'])
    reference = getattr(load_module('reference', directory / 'reference.py'), task['entry_point'])
    # Some official test bodies call the entry point by name for expected values.
    context = {task['entry_point']: reference}
    exec(task['test'], context)
    check = context['check']
    try:
        check(candidate)
        result = {'implementation_status': 'passed', 'implementation_tests_pass': True}
    except Exception as exc:
        result = {'implementation_status': 'failed', 'implementation_tests_pass': False,
                  'test_error': f'{type(exc).__name__}: {exc}'[:500]}
    contract = task['contract']
    if contract['contract_parser_status'] != 'parsed':
        return result
    pre = contract['preconditions']
    post = contract['postconditions']
    namespace = vars(sys.modules['candidate'])
    cases = collect_inputs(check, reference)
    probes = []
    for args, kwargs in cases:
        binding = inspect.signature(candidate).bind(*copy.deepcopy(args), **copy.deepcopy(kwargs))
        binding.apply_defaults()
        env = dict(binding.arguments)
        before = copy.deepcopy(env)
        state = {'args': repr(args), 'kwargs': repr(kwargs)}
        try:
            failed = next((p for p in pre if not eval(p, {**namespace, **env})), None)
            if failed is not None:
                probes.append(dict(state, kind='precondition_excluded', expression=failed))
                continue
            output = reference(*binding.args, **binding.kwargs)
            env['__return__'] = env['_'] = output
            env['__old__'] = type('OldArguments', (), before)()
            failed = next((p for p in post if not eval(p, {**namespace, **env})), None)
            if failed is not None:
                probes.append(dict(state, kind='reference_rejected', expression=failed, expected=repr(output)))
        except Exception as exc:
            probes.append(dict(state, kind='contract_probe_error', error=f'{type(exc).__name__}: {exc}'[:500]))
    result.update(reference_inputs_probed=len(cases), reference_probe_findings=probes)
    if task['task_id'] == 'HumanEval/6':
        # The team demo uses mutant m1 on this one valid balanced group.
        # This probe illustrates one wrong output and does not contribute to mutation scores.
        text = '()'
        bad_output = [0]
        env = dict(inspect.signature(candidate).bind(text).arguments)
        try:
            applies = all(eval(p, {**namespace, **env}) for p in pre)
            accepts_bad = applies and all(eval(p, {**namespace, **env, '__return__': bad_output, '_': bad_output}) for p in post)
            result['demo_probe'] = {'input': text, 'reference_output': reference(text),
                                    'implementation_output': candidate(text),
                                    'wrong_output': bad_output, 'pre_holds': applies,
                                    'accepts_wrong_output': accepts_bad}
        except Exception as exc:
            result['demo_probe'] = {'input': text, 'probe_error': type(exc).__name__}
    return result


if __name__ == '__main__':
    resource.setrlimit(resource.RLIMIT_CPU, (6, 8))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    resource.setrlimit(resource.RLIMIT_FSIZE, (0, 0))
    directory = Path(sys.argv[1])
    print(json.dumps(audit(directory)))
