# What a Small Model Reads Matters More Than How Long It Reads: Choosing Training Data Under a Compute Budget

CS-433 Machine Learning (EPFL), Project 2, Option A: "Build your own LLM under a compute budget".

**In one sentence:** we train a small language model from scratch with at most 3e18 FLOPs, and we study one lever,
the **training data**, to make it better at math and Python problems.

The code is the course starter kit (a fork of [nanochat](https://github.com/karpathy/nanochat)) plus our own scripts.
The starter kit's README is kept as [README_STARTER.md](README_STARTER.md). It explains the setup, the pipeline and
the rules in detail.

---

## 1. Result

The score is measured on the validation suite (638 problems) with the official solver (one greedy answer per
problem). Each of the four subsets counts for 25% of the final score.

| Model | arithmetic | gsm8k_easy | python_math | mbpp_easy | **Final score** | Training FLOPs | Share of budget |
|---|---|---|---|---|---|---|---|
| **Submitted model** (job 5313168) | 15.5 | 20.4 | 75.0 | 0.0 | **27.73** | 2.707e18 | **90.2%** |
| Our baseline (L40S, job 5219568) | 1.5 | 6.1 | 18.0 | 0.0 | 6.41 | 1.057e18 | 35.2% |
| Official baseline (A100, handout) | 2.0 | 7.5 | 26.0 | 0.0 | 8.87 | 1.057e18 | 35.2% |

- **Compute of the submitted model:** pretraining 2.434e18 FLOPs (81.1%), SFT 2.722e17 (9.1%), RL 0.
  We used no model to select data, so the declared data cost C_data is 0.
- **Noise:** we trained this recipe four times (26.61, 28.91, 27.73 and 25.49; the last two are complete rebuilds by
  `runs/experiment.sh`, jobs 5313168 and 5341982). Mean ± standard deviation: **27.18 ± 1.47**.
- **Report:** [report/report.pdf](report/report.pdf) (4 pages + appendix) explains every choice, with the ablations
  behind it.

**The recipe** (all data comes from the course catalog):

| Stage | What we do |
|---|---|
| Model | d12 from the starter kit, unchanged (12 layers, width 768, context 1024) |
| Pretraining | 6000 steps × 512 sequences × 1024 tokens = 3.15B tokens: **70% FineWeb + 30% FineMath** |
| SFT ("COMBO") | `gsm8k:4,mbpp:8,tinygsm_700k:2,gsm8k_short:8`, without SmolTalk |
| RL | not used |

In an SFT mixture, `source:N` means "use this source N times". `tinygsm_700k` is the whole TinyGSM shard of the
catalog (679K problems). `gsm8k_short` is a selection of the GSM8K training problems that need only one or two
calculator calls (filter `gsm8k_le2_calls` in [my_filters.py](my_filters.py)). It selects problems; it never
changes their text.

---

## 2. Reproduce the submitted model

You need one CUDA GPU (we used an NVIDIA L40S, 48 GB), internet access (the datasets are downloaded from the Hugging
Face Hub) and about **8 hours**. The script installs `uv` if it is missing, then the Python environment
(Python ≥ 3.10, PyTorch 2.9.1, see `pyproject.toml` and `uv.lock`).

Run it from the root of the repository, on one GPU:

```bash
bash runs/experiment.sh
```

Or on the EPFL cluster (SLURM). This version starts from a new, empty directory and stops if the data differ from
ours. The log goes to `logs/<job id>_experiment.out`.

```bash
sbatch runs/run_experiment.run
```

### What the script does

[runs/experiment.sh](runs/experiment.sh) runs these steps in order and stops at the first error.

1. **Environment.** `uv sync --extra gpu`, then it activates `.venv`.
2. **Data** (about 1.5 h, CPU). It downloads the catalog datasets and builds the 7 sources of
   [configs/data/final.json](configs/data/final.json) with the standard pipeline: exact deduplication, removal of
   every document that overlaps the validation suite (decontamination), and a train/val split.
   [runs/build_sources.sh](runs/build_sources.sh) builds each source under a lock and checks that the build holds the
   expected number of rows. Then the script compares the **fingerprint** of each source (a hash of its definition and
   of its documents) with the one of our runs.
3. **Tokenizer** (a few minutes). The fixed tokenizer of the starter kit, the same for every team.
4. **Pretraining** (about 5.6 h). d12, 6000 steps, 70% FineWeb + 30% FineMath. It saves a checkpoint every 1500 steps,
   so a stopped job can resume.
5. **SFT** (about 40 min). One pass over the COMBO mixture (671 steps). We keep the final checkpoint.
6. **Evaluation** (about 1 min). The official evaluation on the validation suite. It writes
   `results/final/d12_final.json` and the answer to every problem in `results/final/d12_final_outputs.jsonl`.
7. **Package.** `scripts.make_submission` writes `submission/`, with our filled data card
   [configs/data_card.json](configs/data_card.json).
8. **Checks** of the course checklist: `scripts.evaluate --submission submission/` (what the graders run) and
   `scripts.check_flops --depth 12` (are the FLOP formulas of the model correct?).

### Options

Set them as environment variables in front of the command.

| Variable | Default | Effect |
|---|---|---|
| `NPROC` | `1` | number of GPUs on one node (same FLOPs, same recipe, faster) |
| `STRICT_DATA` | empty (`1` in `run_experiment.run`) | `1`: stop if a data source has a different fingerprint from ours; empty: only warn |
| `RESUME_FROM_STEP` | `-1` (start from scratch) | resume a stopped pretraining from its checkpoint at step 1500, 3000 or 4500 |
| `SKIP_PRETRAIN` | empty | `1`: reuse an existing pretrained model `d12_final`, and skip data, tokenizer and pretraining |
| `NANOCHAT_BASE_DIR` | `~/.cache/nanochat` (`/scratch/$USER/nanochat_repro` in `run_experiment.run`) | where data, tokenizer and checkpoints are written |

If the GPU runs out of memory, lower `PRE_DEVICE_BS` (default 32) and `SFT_DEVICE_BS` (default 16). The number of
sequences per step stays the same, so the result does not change.

Examples:

```bash
NPROC=4 bash runs/experiment.sh
```

```bash
sbatch --export=ALL,RESUME_FROM_STEP=4500 runs/run_experiment.run
```

### What you should see at the end

In the output (or in `logs/<job id>_experiment.out`):

- seven lines `[fingerprint] … OK`, one per data source: the data are the same as ours;
- `Training mixture: 1,409,840 rows: gsm8k x4 (7,100 rows), mbpp x8 (446 rows), tinygsm_700k x2 (679,132 rows), gsm8k_short x8 (2,451 rows)`;
- the budget report, printed after each evaluation:
  ```
  C_total: 2.707e+18 FLOPs ( 90.22% of budget B=3.0e+18)
   status: OK, within budget
  ```
- `FINAL SCORE:` close to **27.7**. GPU training is not bit-for-bit reproducible: our four runs of this recipe
  scored between 25.5 and 28.9;
- `OK: estimates match the measured FLOPs` (from `check_flops`), then `experiment.sh finished at …`.

**Note on the runner version.** The submitted weights come from job 5313168, which ran `runs/experiment.sh` as it
was in commit `26152d8`. After that run we changed two lines that do not affect training (commit `3f88562`):

- we added `python -m scripts.prepare_data --config configs/data/final.json`. All sources are already built at that
  point, so it changes nothing, but `make_submission` no longer warns that the runner does not call
  `scripts.prepare_data`;
- we replaced `check_flops --depth 12 --max-seq-len 1024` by `check_flops --depth 12` (the command of the handout).
  With a context of 1024 tokens, the starter kit's *inference* (prefill) estimate is 7.3% off, so the check failed.
  The *training* estimate, which defines the budget, is exact (0.00%). We did not change the model code.

This is why `logs/5313168_experiment.out` ends with that warning and with `MISMATCH`.

---

## 3. Where the weights are

The weights (`*.pt` files) are **not in git**: they are too large for GitHub (100 MB limit) and `.gitignore`
excludes them. They are on the EPFL cluster, in the directory of the reproducibility run:

- `/scratch/ebarde/nanochat_repro/chatsft_checkpoints/d12_final/`: the submitted model (SFT, step 671);
- `/scratch/ebarde/nanochat_repro/base_checkpoints/d12_final/`: the pretrained model;
- the cluster copy of `submission/policy/`: the packaged model (`model_000671.pt` and `tokenizer/token_bytes.pt`).

> **Weights temporarily unavailable.** On 17 December 2026 the EPFL clusters (SCITAS) were shut down for security
> updates. We will upload the weights to this shared Google Drive folder as soon as access is back:
> **https://drive.google.com/drive/folders/1PS37dzhtmYFDNpPPTYuBgH1kZDvHzg91?usp=sharing**
>
> The folder will contain `model_000671.pt` (the submitted SFT model), `tokenizer/token_bytes.pt`, and the pretrained
> model `model_006000.pt`. To evaluate the submitted model, put `model_000671.pt` in `submission/policy/` and
> `token_bytes.pt` in `submission/policy/tokenizer/`, then run the command below.

Git holds the rest of [submission/](submission/): the data card, the data manifest (fingerprint of every source), a
copy of the runner, and `policy/meta_000671.json`, the model configuration with its **compute ledger** (the FLOPs of
each training stage).

**How `submission/` was made.** The packaging step of the runner wrote it in job 5313168. Then we repackaged it on the cluster,
**without retraining**, to add the filled data card and the corrected runner:

```bash
NANOCHAT_BASE_DIR=/scratch/ebarde/nanochat_repro python -m scripts.make_submission --model sft:d12_final --runner runs/experiment.sh --data-card configs/data_card.json --out submission/
```

To evaluate the package exactly as the graders do (the weights must be in `submission/policy/`):

```bash
python -m scripts.evaluate --submission submission/
```

---

## 4. Rerun an exploration experiment

We chose the recipe through several waves of experiments. Each wave has one file in
[configs/sweeps/](configs/sweeps/). Its header (lines starting with `#`) gives the question, the reference run, the
exact `sbatch` command, the cluster account and the job id with its result. Each other line is one run:
`<name> <mixture>`. Exploration uses the data config [configs/data/data_exp.json](configs/data/data_exp.json), which
contains every source we tried.

Three SLURM scripts run them. Each one writes its scores to `results/` and its log to `logs/<job id>_<script>.out`.

- [runs/sft_sweep.run](runs/sft_sweep.run) `<sweep file>`: one SFT per line of the file, all on the **same**
  pretrained model (`BASE_TAG`, default `d12_baseline`). After each SFT it runs the official evaluation, the error
  analysis and 40 full answers per subset, then it writes a comparison table.
- [runs/pretrain_mix.run](runs/pretrain_mix.run) `<tag> "<mixture>"`: a pretraining on the given mixture, then the
  same SFT for every run, then the evaluation. By default it trains a small d8 model; the final-scale settings are
  passed with `--export` (see below).
- [runs/eval_sft_ckpts.run](runs/eval_sft_ckpts.run): evaluates every saved checkpoint of one SFT run
  (`TAG`, default `d12_baseline`), to see when the SFT gains its score.

These scripts need the pretrained model they start from in `NANOCHAT_BASE_DIR` (default `/scratch/$USER/nanochat`).
The baseline model `d12_baseline` comes from the starter's `runs/baseline.sh`, run through our SLURM wrapper:

```bash
sbatch runs/run_baseline.run
```

Examples, taken from the sweep files:

```bash
sbatch runs/sft_sweep.run configs/sweeps/sft_round1.txt
```

```bash
sbatch --export=ALL,BASE_TAG=d12_fs_fw70_fm30 runs/sft_sweep.run configs/sweeps/final_confirm.txt
```

```bash
sbatch --time=20:00:00 --export=ALL,DEPTH=12,ITERS=6000,BATCH=512,DEVICE_BS=32,SAVE_EVERY=1500 runs/pretrain_mix.run d12_fs_fw70_fm30 "fineweb6:0.7,finemath:0.3"
```

```bash
sbatch runs/eval_sft_ckpts.run
```

The team used two cluster accounts, so the pretrained models of different waves live in different scratch
directories. The header of each sweep file says which account ran it.

---

## 5. Code organization

What we **added** to the starter kit:

```
├── README.md                 # this file
├── README_STARTER.md         # the starter kit's README (renamed): setup, pipeline, rules
├── my_filters.py             # our data selection filter: GSM8K train problems with 1-2 calculator calls
├── configs/
│   ├── data/final.json       # data of the submitted model (7 sources)
│   ├── data/data_exp.json    # every data source used during exploration
│   ├── data_card.json        # our filled data card, copied into submission/
│   └── sweeps/*.txt          # one file per wave of experiments: runs, mixtures, sbatch command, job id
├── runs/
│   ├── experiment.sh         # the experiment runner: rebuilds the submitted model from scratch
│   ├── run_experiment.run    # SLURM wrapper of experiment.sh (empty directory, strict data check)
│   ├── build_sources.sh      # builds data sources (one lock per source) and checks each build
│   ├── sft_sweep.run         # exploration: several SFT mixtures on one pretrained model
│   ├── pretrain_mix.run      # exploration: pretraining on one mixture, then a fixed SFT
│   ├── eval_sft_ckpts.run    # exploration: evaluates every saved checkpoint of an SFT run
│   ├── run_baseline.run      # SLURM wrapper of the starter's runs/baseline.sh
│   └── rl_ablation.run       # test of the kit's RL stage on a final checkpoint (not used in the submitted model)
├── analysis/
│   ├── error_analysis.py     # sorts every wrong answer by error type; comparison tables
│   └── dump_generations.py   # regenerates full answers (40 per subset) to see calculator use
├── results/                  # every score and error analysis (index: results/README.md)
├── logs/                     # SLURM log of every job, named <job id>_<script>.out
├── submission/               # the packaged submitted model (weights not in git, section 3)
└── submission_baseline/      # the packaged baseline, written by the starter's runs/baseline.sh
```

**No fixed file was modified** (the list is in §7 of [README_STARTER.md](README_STARTER.md)). In fact we changed no
file of the starter kit at all: `nanochat/`, `scripts/`, `tasks/`, `solvers/`, `data/` and `runs/baseline.sh` are
exactly as in the starter commit `a5c7c4a`. This command prints nothing:

```bash
git diff --stat a5c7c4a HEAD -- nanochat scripts tasks solvers data runs/baseline.sh runs/smoke_cpu.sh
```

---

## 6. Results and logs

Every number comes from a file in [results/](results/), and every job left its log in [logs/](logs/).
[results/README.md](results/README.md) maps each wave to its sweep file, its jobs, its result files and its logs.

| What | Where |
|---|---|
| Submitted model: scores and compute ledger | [results/final/d12_final.json](results/final/d12_final.json), [logs/5313168_experiment.out](logs/5313168_experiment.out) |
| Submitted model: error analysis | [results/analysis/d12_final/report.md](results/analysis/d12_final/report.md) |
| Second rebuild of the submitted recipe (job 5341982) | [results/final/d12_final_repro2.json](results/final/d12_final_repro2.json), [logs/5341982_experiment.out](logs/5341982_experiment.out) |
| RL test, not used in the submitted model (job 5345509) | [results/rl/](results/rl/), [logs/5345509_rl_ablation.out](logs/5345509_rl_ablation.out) |
| Baseline | [results/d12_baseline.json](results/d12_baseline.json), [logs/5219568.out](logs/5219568.out) |
| One summary table per wave | [round1](results/round1_summary.md), [H3](results/h3_summary.md), [round2](results/round2_summary.md), [round3](results/round3_summary.md), [round4](results/round4_summary.md) |
| Round 5 (final choice) | [results/sft/d12_fs_fw70_fm30__final_confirm_comparison.md](results/sft/d12_fs_fw70_fm30__final_confirm_comparison.md), [results/sft/d12_baseline__sft_round4e_comparison.md](results/sft/d12_baseline__sft_round4e_comparison.md) |

File names follow the run names: `<pretrained model>__<run name>`, for example
`results/sft/d12_fs_fw70_fm30__F_COMBO_rep.json` is the run `F_COMBO_rep` of
[configs/sweeps/final_confirm.txt](configs/sweeps/final_confirm.txt) on the FineMath model `d12_fs_fw70_fm30`.
