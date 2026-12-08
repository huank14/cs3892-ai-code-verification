#!/bin/bash
# Run the CrossHair contract x implementation matrix on ACCRE (SLURM).
#
# One-time setup on an ACCRE login node:
#   git clone https://github.com/huank14/cs3892-ai-code-verification.git
#   cd cs3892-ai-code-verification
#   sinfo -s                 # pick a CPU partition and set --partition below if your account needs one
#
# Submit from the repository root (defaults reproduce the reported setup: combined mode, 60 s, all tasks):
#   sbatch fm/accre/run_matrix.sbatch
#
# Override any setting with --export (comma-separated lists use ':' inside values):
#   sbatch --export=ALL,RUN_NAME=final30,MODES=combined:unbounded fm/accre/run_matrix.sbatch
#   sbatch --export=ALL,RUN_NAME=human-final,CONTRACTS=human,KINDS=reference:mutant:qwen fm/accre/run_matrix.sbatch
#   sbatch --export=ALL,TASKS=HumanEval/40,RUN_NAME=smoke --time=00:30:00 --cpus-per-task=4 fm/accre/run_matrix.sbatch
#   # integration check of the final V2 samples on the 6 pilot task folders (not a final result):
#   sbatch --export=ALL,RUN_NAME=final-v2-pilot6,TASKS=HumanEval/0:HumanEval/6:HumanEval/8:HumanEval/12:HumanEval/28:HumanEval/40 fm/accre/run_matrix.sbatch
#
# Settings (environment variables):
#   RUN_NAME   prefix of the output directory              (default: accre)
#   TASKS      "all" or HumanEval ids separated by ':'      (default: all)
#   CONTRACTS  glob on contract id: "*", "human", "qwen_v2_*" (default: *)
#   KINDS      implementation kinds, ':'-separated          (default: reference:mutant:qwen:self)
#   SAMPLES    AI samples file, relative to the repo root   (default: ai/final/results/samples.json)
#   MANIFEST   task manifest checked when TASKS=all         (default: ai/tasks/final-v2-manifest.json)
#   ALLOW_PARTIAL 1 = run TASKS=all even if task folders do not match the manifest (default: 0)
#   MODES      analysis modes, ':'-separated               (default: combined)
#   TIMEOUT    CrossHair --per_condition_timeout, seconds   (default: 60; frozen by the protocol)
#   WORKERS    parallel checks                              (default: SLURM_CPUS_PER_TASK)
#   PYTHON     interpreter used to build the venv           (default: python3.13, else python3)
#   MODULES    Lmod modules to load first, ':'-separated    (default: none; see `module spider Python`)
#   VENV       virtualenv location, outside the repo        (default: $HOME/.venvs/cs3892-fm)
#   VALIDATE   1 = re-check mutant witnesses first          (default: 0; rewrites validation.json)
#   OVERWRITE  1 = allow reusing an existing output dir     (default: 0)
#   DRY_RUN    1 = print the commands, run nothing heavy    (default: 0)
#
# Output: fm/results/<RUN_NAME>-<mode>-t<TIMEOUT>/ (results.jsonl, run_meta.json, summary.md, logs/)
# plus a .tar.gz of each directory next to it for scp back.

#SBATCH --job-name=crosshair-matrix
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --mem-per-cpu=2G
#SBATCH --time=12:00:00
#SBATCH --output=%x-%j.out
##SBATCH --partition=CHANGE_ME
##SBATCH --account=CHANGE_ME
##SBATCH --mail-type=END,FAIL
##SBATCH --mail-user=CHANGE_ME

set -euo pipefail

RUN_NAME=${RUN_NAME:-accre}
TASKS=${TASKS:-all}
CONTRACTS=${CONTRACTS:-*}
KINDS=${KINDS:-reference:mutant:qwen:self}
SAMPLES=${SAMPLES:-ai/final/results/samples.json}
MANIFEST=${MANIFEST:-ai/tasks/final-v2-manifest.json}
ALLOW_PARTIAL=${ALLOW_PARTIAL:-0}
MODES=${MODES:-combined}
TIMEOUT=${TIMEOUT:-60}
WORKERS=${WORKERS:-${SLURM_CPUS_PER_TASK:-8}}
VENV=${VENV:-$HOME/.venvs/cs3892-fm}
VALIDATE=${VALIDATE:-0}
OVERWRITE=${OVERWRITE:-0}
DRY_RUN=${DRY_RUN:-0}

log() { printf '[%s] %s\n' "$(date '+%F %T')" "$*"; }
die() { log "ERROR: $*" >&2; exit 1; }
run() { log "+ $*"; if [[ $DRY_RUN != 1 ]]; then "$@"; fi; }

# ---------- locate the repository ----------
REPO=${REPO:-${SLURM_SUBMIT_DIR:-$PWD}}
[[ -d $REPO/fm/pipeline ]] || die "$REPO is not the repository root (no fm/pipeline). Submit from the repo root or set REPO."
FM=$REPO/fm
cd "$FM"

log "job ${SLURM_JOB_ID:-local} on $(hostname), ${WORKERS} workers"
log "repo $REPO at $(git -C "$REPO" rev-parse --short HEAD 2>/dev/null || echo 'no git')"
if [[ -n $(git -C "$REPO" status --porcelain --untracked-files=no 2>/dev/null) ]]; then
    log "WARNING: tracked files are modified; run_meta.json will record git_dirty"
fi

# ---------- Python environment ----------
if [[ -n ${MODULES:-} ]]; then
    IFS=':' read -r -a mods <<< "$MODULES"
    # loaded even in DRY_RUN: it is cheap and decides which python3 is found below
    log "+ module load ${mods[*]}"
    set +u; module load "${mods[@]}" || die "module load ${mods[*]} failed (see module spider python)"; set -u
fi
if [[ -z ${PYTHON:-} ]]; then
    PYTHON=$(command -v python3.13 || command -v python3 || true)
fi
[[ -n $PYTHON ]] || die "no python3 found; set PYTHON or MODULES"
pyver=$("$PYTHON" -c 'import sys; print("%d.%d" % sys.version_info[:2])')
case $pyver in
    3.10|3.11|3.12|3.13) ;;
    *) die "Python $pyver at $PYTHON; CrossHair 0.0.110 needs 3.10-3.13 (the pilot used 3.13)";;
esac
[[ $pyver == 3.13 ]] || log "WARNING: Python $pyver, the pilot used 3.13; versions are recorded in run_meta.json"

# The cluster's software stack puts its own site-packages on PYTHONPATH (it disables PyPI's
# manylinux wheels, so pip tries to compile z3 from source) and sets PIP_CONFIG_FILE to its
# wheelhouse. The venv is self-contained: drop both so we get the exact PyPI builds.
unset PYTHONPATH
export PYTHONNOUSERSITE=1 PIP_CONFIG_FILE=/dev/null

PY=$VENV/bin/python
want='crosshair 0.0.110 z3 5.1.0'
have() { "$PY" -c 'import crosshair, z3; v = z3.get_version_string(); print("crosshair", crosshair.__version__, "z3", ".".join(v.split(".")[:3]))' 2>/dev/null || true; }
if [[ ! -x $PY || $(have) != "$want" ]]; then
    log "building venv at $VENV with $PYTHON ($pyver)"
    run "$PYTHON" -m venv "$VENV"
    run "$PY" -m pip install --quiet --upgrade pip
    run "$PY" -m pip install --quiet -r "$FM/requirements.txt"
fi
if [[ $DRY_RUN != 1 ]]; then
    got=$(have)
    [[ $got == "$want" ]] || die "venv has '$got', expected '$want'"
    log "$got, Python $("$PY" -c 'import sys; print(sys.version.split()[0])')"
fi

# one CrossHair process per worker; keep libraries from spawning extra threads
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1

# ---------- task list ----------
if [[ $TASKS == all ]]; then
    task_args=(all)
    task_list=$(cd "$FM/tasks" && ls -d HumanEval_* | sed 's/_/\//' | sort -t/ -k2 -n | tr '\n' ' ')
else
    IFS=':' read -r -a task_args <<< "$TASKS"
    task_list="${task_args[*]}"
fi
log "tasks: $task_list"

[[ $SAMPLES == /* ]] || SAMPLES=$REPO/$SAMPLES
[[ -f $SAMPLES ]] || die "samples file $SAMPLES not found"
log "samples: $SAMPLES"
if [[ $TASKS == all ]]; then
    # --tasks all runs whatever folders exist; refuse to call that the final run unless it matches the manifest
    [[ $MANIFEST == /* ]] || MANIFEST=$REPO/$MANIFEST
    [[ -f $MANIFEST ]] || die "manifest $MANIFEST not found"
    missing=$("$PYTHON" - "$MANIFEST" "$FM/tasks" <<'PYEOF'
import json, sys, pathlib
want = [t['task_id'] if isinstance(t, dict) else t for t in json.load(open(sys.argv[1]))['tasks']]
have = {p.name.replace('_', '/') for p in pathlib.Path(sys.argv[2]).glob('HumanEval_*')}
print(' '.join(t for t in want if t not in have))
PYEOF
)
    if [[ -n $missing ]]; then
        msg="$(wc -w <<< "$missing" | tr -d ' ') manifest tasks have no fm/tasks folder: $missing"
        [[ $ALLOW_PARTIAL == 1 ]] && log "WARNING: $msg" || die "$msg (set ALLOW_PARTIAL=1 for a partial run)"
    fi
fi

# ---------- preflight ----------
run "$PY" -m unittest discover -s pipeline/tests -t . -q
if [[ $VALIDATE == 1 ]]; then
    # shellcheck disable=SC2086
    run "$PY" -m pipeline.validate_mutants $task_list --timeout "$TIMEOUT"
fi

# ---------- matrix runs ----------
IFS=':' read -r -a modes <<< "$MODES"
outs=()
for mode in "${modes[@]}"; do
    case $mode in unbounded|bounded|combined) ;; *) die "unknown mode '$mode'";; esac
    out=results/${RUN_NAME}-${mode}-t${TIMEOUT%.*}
    if [[ -s $out/results.jsonl && $OVERWRITE != 1 ]]; then
        die "$FM/$out already has results; choose another RUN_NAME or set OVERWRITE=1"
    fi
    log "=== mode $mode -> fm/$out"
    start=$SECONDS
    run "$PY" -m pipeline.run_matrix --tasks "${task_args[@]}" \
        --contracts "$CONTRACTS" --kinds "${KINDS//:/,}" --samples "$SAMPLES" \
        --timeout "$TIMEOUT" --workers "$WORKERS" \
        --mode "$mode" --contract-signature --out "$out"
    log "mode $mode finished in $(( (SECONDS - start) / 60 )) min"
    outs+=("$out")
done

# ---------- package ----------
for out in "${outs[@]}"; do
    if [[ $DRY_RUN != 1 ]]; then
        tar -czf "$out.tar.gz" -C "$(dirname "$out")" "$(basename "$out")"
        log "fm/$out.tar.gz ($(du -h "$out.tar.gz" | cut -f1))"
        [[ -f $out/summary.md ]] && head -n 40 "$out/summary.md"
    fi
done
log "done. Copy back with: scp <vunetid>@login.accre.vanderbilt.edu:$FM/results/${RUN_NAME}-*.tar.gz ."
