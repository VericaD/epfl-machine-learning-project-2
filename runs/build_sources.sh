#!/bin/bash
# Build the data sources named in mixtures, one lock per source, then CHECK each build.
#   bash runs/build_sources.sh <data config> "<mixture>[,<mixture>...]"
#   e.g. bash runs/build_sources.sh configs/data/data_exp.json "fineweb6:1.0,gsm8k:4,tinygsm_700k:1"
# Lock = mkdir (atomic on the shared /scratch). flock is NOT shared across nodes there: in round 3 two jobs on two
# nodes built gsm8k_short at the same time, one crashed and the other trained on 0 rows of it (H5 void).
# Check = the train files really hold the rows the manifest announces; otherwise rebuild with --force, then fail.
set -e
CONFIG="${1:?usage: build_sources.sh <config> <mixtures>}"
SOURCES=$(echo "$2" | tr ', ' '\n\n' | cut -d: -f1 | grep -v '^$' | sort -u)

check_source() {
python - "$1" <<'EOF'
import glob, os, sys
from nanochat.datapipe import read_manifest, source_root
name = sys.argv[1]
for kind in ("sft", "pretrain"):
    m = read_manifest(name, kind)
    if m is not None:
        break
if m is None:
    sys.exit(f"[check] {name}: no manifest")
root, n = source_root(name, kind), m["counts"]["train"]
if kind == "sft":
    # count only real conversations: in round 4 an old broken build held 2,451 EMPTY lines, which a plain line count
    # accepted while chat_sft (tasks/customjson.py skips blank lines) loaded 0 rows
    import json
    path, got = os.path.join(root, "train.jsonl"), 0
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    got += bool(line.strip()) and bool(json.loads(line).get("messages"))
                except (json.JSONDecodeError, AttributeError):
                    pass
    ok = got == n > 0
else:
    got = len(glob.glob(os.path.join(root, "train", "*.parquet")))
    ok = got > 0 and n > 0
print(f"[check] {kind} {name}: manifest train={n:,}, found {'rows' if kind == 'sft' else 'parquet files'}={got:,} -> {'OK' if ok else 'BROKEN'}")
sys.exit(0 if ok else 1)
EOF
}

for SRC in $SOURCES; do
    LOCK="$NANOCHAT_BASE_DIR/.lock.$SRC.d"
    find "$LOCK" -maxdepth 0 -mmin +240 -exec rmdir {} \; 2>/dev/null || true   # stale lock of a killed job
    until mkdir "$LOCK" 2>/dev/null; do echo "waiting for the lock of $SRC"; sleep 30; done
    trap 'rmdir "$LOCK" 2>/dev/null' EXIT
    python -m scripts.prepare_data --config "$CONFIG" --only "$SRC"
    if ! check_source "$SRC"; then
        python -m scripts.prepare_data --config "$CONFIG" --only "$SRC" --force
        check_source "$SRC"
    fi
    rmdir "$LOCK"; trap - EXIT
done
