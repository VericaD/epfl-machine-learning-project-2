#!/bin/bash
# =============================================================================
# runs/experiment.sh: rebuilds our SUBMITTED model from scratch, end to end, without manual steps.
#
#   data (catalog only, dedup + decontamination)  ->  fixed tokenizer
#   ->  pretrain d12, 6000 steps x 512 x 1024 tokens, 70% FineWeb + 30% FineMath    C_pretrain 2.434e18 (81.1% of B)
#   ->  SFT "COMBO": gsm8k x4, mbpp x8, TinyGSM (all 679K rows) x2, short GSM8K x8, no SmolTalk    C_SFT 2.72e17
#   ->  official evaluation (greedy)  ->  packaging with make_submission
#
# Total: 2.71e18 FLOPs = 90.2% of B = 3e18. No RL.
# Validation score of this recipe (three runs, jobs 5286759, 5310908, 5313168): 26.61, 28.91, 27.73; mean 27.75.
# The submitted model is the one this script rebuilt from scratch in job 5313168 (27.73).
# Measured on 1x L40S: data ~1.5 h (downloads), pretraining ~5.6 h, SFT ~38 min, evaluation ~1 min: ~8.2 h in all.
# Why every choice: report/BROUILLON_RAPPORT.md (H1, H4, H5, H6, the final choice of section 9 and the
# reproducibility run of section 9b).
#
#   bash runs/experiment.sh                         # 1 GPU
#   NPROC=4 bash runs/experiment.sh                 # 4 GPUs on one node
#   sbatch runs/run_experiment.run                  # on the EPFL cluster (fresh NANOCHAT_BASE_DIR, strict data check)
#
# Options (environment):
#   STRICT_DATA=1        stop if a data source does not have the fingerprint of our round-4 runs (default: warn only)
#   RESUME_FROM_STEP=N   resume a killed pretraining from its checkpoint at step N (saved every 1500 steps)
#   SKIP_PRETRAIN=1      reuse an existing base checkpoint $TAG (data, tokenizer and pretraining skipped)
# =============================================================================
set -e
export OMP_NUM_THREADS=1
export NANOCHAT_BASE_DIR="${NANOCHAT_BASE_DIR:-$HOME/.cache/nanochat}"
NPROC="${NPROC:-1}"
WANDB_RUN="${WANDB_RUN:-dummy}"
TAG="${TAG:-d12_final}"                  # tag of the base AND of the SFT checkpoint
PRE_DEVICE_BS="${PRE_DEVICE_BS:-32}"     # as in our runs (L40S, 48 GB); the total batch (512 x 1024) does not depend on it
SFT_DEVICE_BS="${SFT_DEVICE_BS:-16}"     # as in our runs (sft_sweep.run)
STRICT_DATA="${STRICT_DATA:-}"
RESUME_FROM_STEP="${RESUME_FROM_STEP:--1}"
SKIP_PRETRAIN="${SKIP_PRETRAIN:-}"
DATA_CONFIG=configs/data/final.json
PRETRAIN_MIXTURE="fineweb6:0.7,finemath:0.3"
SFT_MIXTURE="gsm8k:4,mbpp:8,tinygsm_700k:2,gsm8k_short:8"
mkdir -p "$NANOCHAT_BASE_DIR" results/final
echo "experiment.sh | $(date) | NANOCHAT_BASE_DIR=$NANOCHAT_BASE_DIR | NPROC=$NPROC | TAG=$TAG"

# Python environment (uv)
command -v uv &> /dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
[ -d ".venv" ] || uv venv
uv sync --extra gpu
source .venv/bin/activate

if [ "$NPROC" -gt 1 ]; then LAUNCH="torchrun --standalone --nproc_per_node=$NPROC -m"; SEP="--"; else LAUNCH="python -m"; SEP=""; fi

if [ -z "$SKIP_PRETRAIN" ]; then
# -----------------------------------------------------------------------------
# Step 1: data. Every source is built with the standard pipeline (dedup + decontamination against the validation
# suite), one lock per source, then CHECKED: an SFT source must hold as many real conversations as its manifest
# announces, otherwise it is rebuilt (runs/build_sources.sh; two of our runs once trained on 0 rows of gsm8k_short).
#   fineweb      4 files, only to train the fixed tokenizer
#   fineweb6     6 files, 6.26M documents (2.86B tokens)      finemath   8 files, 835K documents (0.82B tokens)
#   gsm8k        GSM8K train (7,100)                          mbpp       MBPP non-test splits (446)
#   tinygsm_700k the whole TinyGSM catalog shard (679,132)    gsm8k_short GSM8K train with 1-2 calculator calls (2,451)
bash runs/build_sources.sh "$DATA_CONFIG" "fineweb,fineweb6,finemath,gsm8k,mbpp,tinygsm_700k,gsm8k_short"
# The standard build of the whole data config: every source is already built and checked above, so this call only
# confirms it ("already built ..., skipping") and changes nothing.
python -m scripts.prepare_data --config "$DATA_CONFIG"

# Same data as our runs? Fingerprint = hash of the spec and of the built documents (nanochat/datapipe.py).
python - "$STRICT_DATA" <<'EOF'
import sys
from nanochat.datapipe import read_manifest
expected = {("pretrain", "fineweb"): "3ffcc40e161c", ("pretrain", "fineweb6"): "dd663ceed59d",
            ("pretrain", "finemath"): "5f89612bf9f8", ("sft", "gsm8k"): "041b5f20507a", ("sft", "mbpp"): "b141a30b4cec",
            ("sft", "tinygsm_700k"): "f7253d358440", ("sft", "gsm8k_short"): "80bb791cf665"}
bad = 0
for (kind, name), fp in expected.items():
    m = read_manifest(name, kind) or {}
    got = (m.get("fingerprint") or "missing")[:12]
    ok = got == fp
    bad += not ok
    print(f"[fingerprint] {kind:8} {name:13} train={m.get('counts', {}).get('train', 0):>10,} {got} "
          f"{'OK' if ok else 'DIFFERENT from our runs (expected ' + fp + ')'}")
if bad and sys.argv[1]:
    sys.exit(f"[fingerprint] {bad} source(s) differ from the data of our runs: stopping (STRICT_DATA=1)")
if bad:
    print(f"[fingerprint] WARNING: {bad} source(s) differ from the data of our runs; continuing")
EOF

# Step 2: tokenizer, the fixed one (BPE, 32K vocab, 2B characters of the source "fineweb"; CPU, free)
[ -f "$NANOCHAT_BASE_DIR/tokenizer/tokenizer.pkl" ] || python -m scripts.tok_train

# -----------------------------------------------------------------------------
# Step 3: pretraining. d12, context 1024, 6000 steps x 512 sequences = 3.15e9 tokens, 70% FineWeb + 30% FineMath
# (token proportions). FineMath = +4.1 points over 100% FineWeb at equal FLOPs (H6). 6000 steps rather than the
# whole budget, to leave room for the SFT. Checkpoint every 1500 steps so that a killed job can resume.
RESUME_ARGS=""
[ "$RESUME_FROM_STEP" -ge 0 ] && RESUME_ARGS="--resume-from-step=$RESUME_FROM_STEP"
$LAUNCH scripts.base_train $SEP \
    --depth=12 --max-seq-len=1024 --window-pattern=L \
    --mixture="$PRETRAIN_MIXTURE" \
    --num-iterations=6000 --batch-size=512 \
    --device-batch-size=$PRE_DEVICE_BS --save-every=1500 $RESUME_ARGS \
    --model-tag=$TAG --run=$WANDB_RUN
fi

# -----------------------------------------------------------------------------
# Step 4: SFT "COMBO", one pass over the mixture, final checkpoint (the SFT gains most while the LR decays).
#   tinygsm_700k x2: all the unique TinyGSM data, seen twice (H1)
#   no SmolTalk:     the model then answers short math questions with the calculator (H4)
#   gsm8k_short x8:  GSM8K problems with at most 2 calculator steps, the distribution of gsm8k_easy (H5)
$LAUNCH scripts.chat_sft $SEP \
    --model-tag=$TAG --output-tag=$TAG \
    --mixture="$SFT_MIXTURE" \
    --device-batch-size=$SFT_DEVICE_BS \
    --val-every=0 --save-every=-1 \
    --run=$WANDB_RUN

# -----------------------------------------------------------------------------
# Step 5: evaluation on the validation suite (official greedy decoding) + compute ledger
$LAUNCH scripts.evaluate $SEP --model sft:$TAG \
    --output results/final/${TAG}.json --save-outputs results/final/${TAG}_outputs.jsonl

# Step 6: packaging (the data card is ours if it exists, otherwise make_submission writes a template)
DATA_CARD_ARGS=""
[ -f configs/data_card.json ] && DATA_CARD_ARGS="--data-card configs/data_card.json"
python -m scripts.make_submission --model sft:$TAG --runner runs/experiment.sh $DATA_CARD_ARGS --out submission/

# Step 7: the checks of the README checklist: the graders' evaluation of the package, and the FLOP counter
python -m scripts.evaluate --submission submission/
# Our architecture is the unmodified d12 of the starter kit. At the default length (256) all three estimates pass.
# Note: at --max-seq-len 1024 the starter's *prefill* (inference) estimate is 7.3% below the measured FLOPs and the
# check fails, while the training estimate, the one that defines the budget, stays exact (0.00%).
python -m scripts.check_flops --depth 12
echo "experiment.sh finished at $(date)"
