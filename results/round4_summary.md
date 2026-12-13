# Round 4 (jobs 5286757-61)

F = FineMath base d12_fs_fw70_fm30 (d12, 6000 steps, 70% fineweb6 + 30% finemath). R = gsm8k:4,mbpp:8,tinygsm_700k:1,smoltalk:1.
d12_baseline__H5_short_fixed is VOID again: gsm8k_short on ebarde held 2,451 empty lines (left by the round-3 race); the row check counted lines, chat_sft loaded 0 rows -> it is a 3rd run of H4_700k. Check fixed (counts parsed conversations).

| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_fs_fw70_fm30 | 4.5 | 12.2 | 69.0 | 9.9 | 23.91 | 1.6e+17 | 0/40 | 34% | 87% | 49% | 12% |
| d12_fs_fw70_fm30__F_R_rep | 4.5 | 19.0 | 67.0 | 3.3 | 23.46 | 1.6e+17 | 0/40 | 18% | 85% | 44% | 7% |
| d12_fs_fw70_fm30__F_H4 | 10.0 | 15.6 | 72.0 | 3.3 | 25.24 | 1.4e+17 | 28/40 | 18% | 75% | 27% | 5% |
| d12_fs_fw70_fm30__F_H5 | 8.0 | 17.7 | 76.0 | 2.2 | 25.97 | 1.4e+17 | 34/40 | 20% | 53% | 25% | 6% |
| d12_fs_fw70_fm30__F_x2 | 3.0 | 19.7 | 69.5 | 8.8 | 25.25 | 3.0e+17 | 0/40 | 44% | 88% | 46% | 13% |
| d12_fs_fw70_fm30__F_COMBO | 8.0 | 23.1 | 72.0 | 3.3 | 26.61 | 2.7e+17 | 32/40 | 28% | 70% | 30% | 7% |
| d12_fs_fw50_fm50 | 4.5 | 17.0 | 70.5 | 7.7 | 24.92 | 1.6e+17 | 1/40 | 24% | 89% | 58% | 6% |
| d12_fs_fw | 1.5 | 11.6 | 60.0 | 1.1 | 18.54 | 1.6e+17 | 0/40 | 48% | 77% | 31% | 13% |
| d12_fs_fw__FW_R_rep | 1.0 | 9.5 | 69.0 | 3.3 | 20.71 | 1.6e+17 | 0/40 | 43% | 84% | 38% | 18% |
| d12_baseline__H5_short_fixed | 5.5 | 18.4 | 64.0 | 0.0 | 21.97 | 1.4e+17 | 26/40 | 20% | 58% | 21% | 15% |
| d12_baseline__H2_700k | 4.5 | 13.6 | 65.5 | 1.1 | 21.18 | 1.7e+17 | 0/40 | 22% | 68% | 34% | 9% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).

| base (+R) | SFT-val bpb before SFT | final (runs) | mean |
|---|---|---|---|
| d12_fs_fw (FineWeb) | 0.811 | 18.54, 20.71 | 19.63 |
| d12_fs_fw70_fm30 (30% FineMath) | 0.639 | 23.91, 23.46 | 23.69 |
| d12_fs_fw50_fm50 (50% FineMath) | 0.616 | 24.92 | 24.92 |

Arithmetic raw traces (n=40) calculator / first calc correct / correct: F+R 0/0/2-3, F_H4 28/16/5, F_H5 33/8/2, F_COMBO 31/9/4, F_x2 0/0/3.
