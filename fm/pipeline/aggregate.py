"""Aggregate one matrix run per EVALUATION_PROTOCOL Sections 5-8 (owner: C).

Reads <run>/summary.csv (per-contract MS / MS_eff from pipeline.summarize), <run>/results.jsonl
and the AI samples index, and writes <run>/aggregate.md and <run>/aggregate.json.

  End-to-end view (primary): every attempted sample; a sample whose contract did not parse
  (GENERATION_FAILURE) has MS = MS_eff = 0. Conditional view: parsed samples only.
  Models and prompt versions are never pooled. Human: one contract per task.
  Paired view: S_LLM(T) = mean end-to-end MS_eff of the model's samples on T,
  d(T) = MS_eff(human_T) - S_LLM(T).
  Determinacy: contract x mutant checks with a determinate verdict / all contract x mutant checks.

Usage (from fm/): python -m pipeline.aggregate results/<run> [--samples ../ai/final/results/samples.json]
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

from pipeline.run_matrix import ai_id
from pipeline.summarize import DETERMINATE

FM = Path(__file__).resolve().parent.parent


def med(xs):
    return st.median(xs) if xs else float('nan')


def mean(xs):
    return st.mean(xs) if xs else float('nan')


def label(model: str, version: str) -> str:
    return f'{model.split("/")[-1]} {version.upper()}'


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('run')
    ap.add_argument('--samples', default=str(FM.parent / 'ai/final/results/samples.json'))
    a = ap.parse_args(argv)
    run = Path(a.run)
    rows = {(r['task'], r['contract']): r for r in csv.DictReader((run / 'summary.csv').open(encoding='utf-8'))}
    recs = [json.loads(l) for l in (run / 'results.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    samples = json.loads(Path(a.samples).read_text(encoding='utf-8'))
    tasks = sorted({t for t, _ in rows}, key=lambda t: int(t.split('/')[1]))

    def score(r):
        ms, eff = float(r['mutation_score']), float(r['mutation_score_eff'])
        return {'ms': ms, 'eff': eff, 'over': r['over_restrictive'] == 'True',
                'domexcl': r['domain_excluding'] == 'True', 'parsed': True,
                'useful': r['over_restrictive'] != 'True' and r['domain_excluding'] != 'True' and ms >= 0.60}

    groups = defaultdict(list)          # label -> [(task, contract_id, score)]
    for s in samples:
        g = label(s['model'], s['prompt_version'])
        cid = ai_id(s['sample_id'])
        r = rows.get((s['task_id'], cid))
        if s['contract_parser_status'] == 'parsed':
            if r is None:
                raise SystemExit(f'parsed sample {cid} on {s["task_id"]} has no summary row')
            groups[g].append((s['task_id'], cid, score(r)))
        else:
            groups[g].append((s['task_id'], cid, {'ms': 0.0, 'eff': 0.0, 'over': False, 'domexcl': False,
                                                 'parsed': False, 'useful': False,
                                                 'failure': s['contract_parser_status']}))
    human = {t: score(rows[(t, 'human')]) for t in tasks if (t, 'human') in rows}

    # determinacy on contract x mutant checks
    det = defaultdict(lambda: [0, 0])
    verdicts = defaultdict(Counter)
    for r in recs:
        if r['impl_kind'] != 'mutant':
            continue
        g = 'human' if r['contract_id'] == 'human' else label(r.get('contract_model') or 'Qwen', 'v2')
        det[g][1] += 1
        det[g][0] += r['verdict'] in DETERMINATE
        verdicts[g][r['verdict']] += 1

    out = {'run': run.name, 'tasks': len(tasks), 'models': {}, 'human': {}, 'paired': {}}
    hm = [v['eff'] for v in human.values()]
    out['human'] = {'n': len(hm), 'median_ms_eff': med(hm), 'mean_ms_eff': mean(hm),
                    'median_ms': med([v['ms'] for v in human.values()]),
                    'eff0': sum(x == 0 for x in hm), 'eff1': sum(x == 1 for x in hm),
                    'over_restrictive': sum(v['over'] for v in human.values()),
                    'domain_excluding': sum(v['domexcl'] for v in human.values()),
                    'useful': sum(v['useful'] for v in human.values()),
                    'determinacy': det['human'], 'mutant_verdicts': dict(verdicts['human'])}
    for g, xs in sorted(groups.items()):
        e2e = [x[2]['eff'] for x in xs]
        cond = [x[2]['eff'] for x in xs if x[2]['parsed']]
        fails = Counter(x[2].get('failure') for x in xs if not x[2]['parsed'])
        per_task = {t: mean([x[2]['eff'] for x in xs if x[0] == t]) for t in tasks}
        d = {t: human[t]['eff'] - per_task[t] for t in tasks if t in human and not per_task[t] != per_task[t]}
        out['models'][g] = {
            'attempted': len(xs), 'parsed': len(cond), 'generation_failures': dict(fails),
            'median_ms_eff_e2e': med(e2e), 'mean_ms_eff_e2e': mean(e2e),
            'median_ms_e2e': med([x[2]['ms'] for x in xs]),
            'median_ms_eff_cond': med(cond), 'mean_ms_eff_cond': mean(cond),
            'eff0': sum(x == 0 for x in e2e), 'eff1': sum(x == 1 for x in e2e),
            'over_restrictive': sum(x[2]['over'] for x in xs),
            'domain_excluding': sum(x[2]['domexcl'] for x in xs),
            'useful': sum(x[2]['useful'] for x in xs),
            'gap_pp': 100 * (out['human']['median_ms_eff'] - med(e2e)),
            'determinacy': det[g], 'mutant_verdicts': dict(verdicts[g]),
            'per_task_S': per_task}
        out['paired'][g] = {'d': d, 'mean_d': mean(list(d.values())), 'median_d': med(list(d.values())),
                            'tasks_d_gt_0.15': sum(v > 0.15 for v in d.values()),
                            'tasks_d_lt_-0.15': sum(v < -0.15 for v in d.values())}

    (run / 'aggregate.json').write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8')
    f2 = lambda x: f'{x:.2f}'
    pct = lambda p: f'{p[0]}/{p[1]} ({100 * p[0] / p[1]:.1f}%)' if p[1] else 'n/a'
    L = [f'# Aggregate results: `{run.name}`', '',
         'EVALUATION_PROTOCOL Sections 5-8. End-to-end: every attempted sample (generation failure = 0). '
         'Conditional: parsed samples only. Models are not pooled.', '',
         '| Contracts | attempted | parsed | median MS_eff (end-to-end) | median MS_eff (parsed) | mean MS_eff (end-to-end) '
         '| MS_eff = 1 | MS_eff = 0 | over-restrictive | useful | gap vs human (pp) | determinacy (x mutants) |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|']
    h = out['human']
    L.append(f'| Human | {h["n"]} | {h["n"]} | {f2(h["median_ms_eff"])} | {f2(h["median_ms_eff"])} | {f2(h["mean_ms_eff"])} '
             f'| {h["eff1"]} | {h["eff0"]} | {h["over_restrictive"]} | {h["useful"]} | | {pct(h["determinacy"])} |')
    for g, m in out['models'].items():
        L.append(f'| {g} | {m["attempted"]} | {m["parsed"]} | {f2(m["median_ms_eff_e2e"])} | {f2(m["median_ms_eff_cond"])} '
                 f'| {f2(m["mean_ms_eff_e2e"])} | {m["eff1"]} | {m["eff0"]} | {m["over_restrictive"]} | {m["useful"]} '
                 f'| {m["gap_pp"]:+.0f} | {pct(m["determinacy"])} |')
    allp = [sum(m['determinacy'][i] for m in out['models'].values()) + h['determinacy'][i] for i in (0, 1)]
    L += ['', f'Determinacy over all contract x mutant checks: {pct(allp)} (target >= 80%).', '',
          'Generation failures: ' + '; '.join(f'{g}: {dict(m["generation_failures"]) or "none"}'
                                              for g, m in out['models'].items()), '',
          '## Paired per-task view', '',
          'S(T) = mean end-to-end MS_eff of the model\'s samples on T; d(T) = MS_eff(human) - S(T).', '',
          '| Task | Human | ' + ' | '.join(f'{g} S(T)' for g in out['models']) + ' |',
          '|---|---|' + '---|' * len(out['models'])]
    for t in tasks:
        L.append(f'| {t} | {f2(human[t]["eff"]) if t in human else "-"} | '
                 + ' | '.join(f2(m['per_task_S'][t]) for m in out['models'].values()) + ' |')
    L += ['', '| | mean d | median d | tasks d > 0.15 | tasks d < -0.15 |', '|---|---|---|---|---|']
    for g, p in out['paired'].items():
        L.append(f'| {g} | {p["mean_d"]:+.2f} | {p["median_d"]:+.2f} | {p["tasks_d_gt_0.15"]} | {p["tasks_d_lt_-0.15"]} |')
    L += ['', '## Contract x mutant verdicts', '', '| Contracts | ' + ' | '.join(sorted(DETERMINATE | {'INCONCLUSIVE', 'TOOL_ERROR', 'CONTRACT_ERROR'})) + ' |',
          '|---|' + '---|' * (len(DETERMINATE) + 3)]
    for g, v in [('human', h['mutant_verdicts'])] + [(g, m['mutant_verdicts']) for g, m in out['models'].items()]:
        L.append(f'| {g} | ' + ' | '.join(str(v.get(k, 0)) for k in sorted(DETERMINATE | {'INCONCLUSIVE', 'TOOL_ERROR', 'CONTRACT_ERROR'})) + ' |')
    (run / 'aggregate.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
