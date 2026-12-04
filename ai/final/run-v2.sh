#!/usr/bin/env bash
set -euo pipefail
umask 077
model=${1:?use qwen or deepseek}
case "$model" in
  qwen)
    for n in $(seq 1 90); do
      curl -fsS --max-time 3 http://127.0.0.1:18392/v1/models > runtime/qwen-models.json 2>/dev/null && break
      sleep 2
    done
    python3 -c 'import json; assert {m["id"] for m in json.load(open("runtime/qwen-models.json"))["data"]} == {"Qwen/Qwen3.8-27B-FP8"}'
    ;;
  deepseek)
    if [[ -z ${DEEPSEEK_API_KEY:-} && -r "$HOME/.config/deepseek.env" ]]; then
      set -a
      source "$HOME/.config/deepseek.env"
      set +a
    fi
    : "${DEEPSEEK_API_KEY:?DeepSeek API credentials must be configured}"
    ;;
  *) exit 2 ;;
esac
args=(--config "ai/configs/$model.json" --tasks ai/tasks/final-v2.jsonl --prompt ai/prompt-format-v2.txt --output "ai/runs/$model-final-v2" --repetitions 3)
first=ai/runs/$model-final-v2/HumanEval_0_1.json
if [[ ! -f "$first" ]]; then
  python3 ai/generate.py "${args[@]}" --first-only
fi
python3 - "$first" <<'PY'
import json, sys
r = json.load(open(sys.argv[1]))
if r['status'] != 'response_received':
    raise SystemExit(f"First request failed: {r['status']} {r.get('http_status', '')}")
print('First recorded response from', r['response_model'], flush=True)
PY
python3 ai/generate.py "${args[@]}" --workers 8
