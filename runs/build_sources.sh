#!/bin/bash
# Build the data sources named in mixtures, ONE LOCK PER SOURCE, so that parallel jobs on the same NANOCHAT_BASE_DIR
# never build the same source at the same time (crash of jobs 5241896/7) but do not wait on unrelated sources
# (a long fineweb6 build must not block the SFT sweeps). Already-built sources are skipped by the pipeline.
#   bash runs/build_sources.sh <data config> "<mixture>[,<mixture>...]"
#   e.g. bash runs/build_sources.sh configs/data/data_exp.json "fineweb6:1.0,gsm8k:4,tinygsm_700k:1"
set -e
CONFIG="${1:?usage: build_sources.sh <config> <mixtures>}"
SOURCES=$(echo "$2" | tr ', ' '\n\n' | cut -d: -f1 | grep -v '^$' | sort -u)
for SRC in $SOURCES; do
    flock "$NANOCHAT_BASE_DIR/.prepare_data.$SRC.lock" python -m scripts.prepare_data --config "$CONFIG" --only "$SRC"
done
