# Results index

Every score of the project, wave by wave. Each wave is defined by a file in [../configs/sweeps/](../configs/sweeps/)
(mixtures, `sbatch` command, job id) and left a log in [../logs/](../logs/), named `<job id>_<script>.out`.
Scores are in % on the validation suite; the final score is the mean of math and code.

## Folders

| Folder | Content |
|---|---|
| `final/` | the submitted model: scores and compute ledger (`d12_final.json`), answer to every problem (`d12_final_outputs.jsonl`) |
| `sft/` | one SFT run each: `<pretrained model>__<run name>.json` (scores and ledger) and `_outputs.jsonl` (answers); `*_comparison.md` = table of one sweep |
| `pretrain/` | one pretraining run each (pretraining, then a fixed SFT): `<tag>.json` and `<tag>_outputs.jsonl` |
| `analysis/` | error analysis of each run (`python -m analysis.error_analysis`): `report.md` (tables and examples) and `summary.json` |
| `raw/` | 40 full answers per subset (`*_raw.jsonl`) and their counts (`*_raw_stats.json`): calculator use, `####` line, first calculation right |
| `sft_ckpt/` | every saved checkpoint of the baseline SFT, evaluated (round 0) |
| `round*_summary.md`, `h3_summary.md` | one summary table per wave: the entry point |

The baseline (job 5219568) is at the top level: `d12_baseline.json` and `d12_baseline_outputs.jsonl`.
Commit `d26dd28` had overwritten `d12_baseline.json` with a later evaluation of the same model (same final
score 6.41, but arithmetic 2.0 and python_math 17.5). It has been restored to the version of job 5219568, which matches
`../logs/5219568.out`.

## Waves

Run names in the result files are the names in the sweep file. `d12_baseline` = the baseline pretrained model,
`d12_fs_fw70_fm30` = the final pretrained model (70% FineWeb + 30% FineMath), `d12_fs_fw` = the same with 100% FineWeb.

| Wave | Question | Sweep file | Jobs (log) | Results |
|---|---|---|---|---|
| Baseline | starting point on our hardware | — (`runs/run_baseline.run`) | 5219568 (`5219568.out`) | `d12_baseline.json`, `raw/d12_baseline_raw*` |
| Round 0 | when does the baseline SFT gain its score? | — (`runs/eval_sft_ckpts.run`) | 5241894 | `sft_ckpt/d12_baseline/`, `analysis/d12_baseline_step*/` |
| Round 1 | more TinyGSM (H1), MetaMathQA (H2) in SFT | `sft_round1.txt` | 5241895 | [round1_summary.md](round1_summary.md), `sft/d12_baseline__sft_round1_comparison.md` |
| H3 | code in pretraining (small d8 model) | `pretrain_h3.txt` | 5247566, 5247567 (first try 5241896/7 crashed) | [h3_summary.md](h3_summary.md), `pretrain/d8_*` |
| Round 2 | all of TinyGSM, no SmolTalk (H4), H2 again; small vs large pretraining | `sft_round2.txt`, `scale_check.txt` | 5248064, 5248823 | [round2_summary.md](round2_summary.md), `sft/d12_baseline__sft_round2_comparison.md` |
| Round 3 | final-scale pretraining with FineMath (H6); TinyGSM ×2, H4, H5 | `pretrain_round3.txt`, `sft_round3a.txt`, `sft_round3b.txt`, `sft_round3c.txt`, `scale_check_700k.txt` | 5249941, 5265037, 5249937, 5249938, 5249940 (crashed), 5265036 | [round3_summary.md](round3_summary.md), `pretrain/d12_fs_*`, `sft/d12_baseline__sft_round3{a,b}_comparison.md` |
| Round 4 | confirm on the final pretrained model; SFT candidates; 50% FineMath | `sft_round4a.txt` … `sft_round4d.txt`, `pretrain_round4.txt` | 5286758, 5286760, 5286757, 5286759, 5286761 | [round4_summary.md](round4_summary.md), `sft/*_sft_round4{a,b,c,d}_comparison.md` |
| Round 5 | final choice: COMBO vs no SmolTalk (rerun); H5 rerun | `final_confirm.txt`, `sft_round4e.txt` | 5310908, 5311258 | `sft/d12_fs_fw70_fm30__final_confirm_comparison.md`, `sft/d12_baseline__sft_round4e_comparison.md` |
| Final | the submitted model, rebuilt from scratch by `runs/experiment.sh` | — (`runs/run_experiment.run`) | 5313168 (`5313168_experiment.out`) | `final/`, `analysis/d12_final/` |

## Runs that did not test what they were meant to test

A data race (two jobs building the same source at the same time) voided three runs. Their files are kept because
the summaries explain them:

- `sft_round3c.txt` (job 5249940) crashed: no result files.
- `d12_baseline__H5_short` (job 5249938) and `d12_baseline__H5_short_fixed` (job 5286758) trained on 0 rows of
  `gsm8k_short`. They are in fact runs of "no SmolTalk" (`H4_700k`). The valid run is `d12_baseline__H5_short_v2`
  (job 5311258). See [round3_summary.md](round3_summary.md) and [round4_summary.md](round4_summary.md).
