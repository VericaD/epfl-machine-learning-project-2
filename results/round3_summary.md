# Round 3 (jobs 5249937/38/40/41, 5265036/37)

R = gsm8k:4,mbpp:8,tinygsm_700k:1,smoltalk:1. H5_short is VOID: it trained on gsm8k_short x8 (0 rows) after a concurrent build (job 5249940 crashed) -> it is a second run of H4_700k.

| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_baseline__H1_tinygsm700k | 2.5 | 15.0 | 67.0 | 0.0 | 21.12 | 1.6e+17 | 0/40 | 52% | 79% | 35% | 14% |
| d12_baseline__R3_ref_rep | 3.0 | 14.3 | 65.0 | 0.0 | 20.57 | 1.6e+17 | 0/40 | 42% | 85% | 45% | 16% |
| d12_baseline__H1_700k_x2 | 1.5 | 11.6 | 74.5 | 2.2 | 22.44 | 3.0e+17 | 0/40 | 50% | 85% | 52% | 14% |
| d12_baseline__H4_700k | 6.5 | 16.3 | 68.0 | 1.1 | 22.98 | 1.4e+17 | 23/40 | 23% | 66% | 34% | 9% |
| d12_baseline__H5_short | 7.5 | 12.2 | 63.0 | 1.1 | 20.96 | 1.4e+17 | 23/40 | 20% | 56% | 25% | 8% |
| d8_fw100__S700_on_d8 | 2.0 | 6.8 | 59.0 | 0.0 | 16.95 | 6.4e+16 | 0/40 | 66% | 69% | 23% | 29% |
| d12_fs_fw | 1.5 | 11.6 | 60.0 | 1.1 | 18.54 | 1.6e+17 | 0/40 | 48% | 77% | 31% | 13% |
| d12_fs_fw70_fm30 | 4.5 | 12.2 | 69.0 | 9.9 | 23.91 | 1.6e+17 | 0/40 | 34% | 87% | 49% | 12% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).

| base (+R) | C_pretrain | SFT-val bpb before SFT | after SFT | final |
|---|---|---|---|---|
| d8_fw100 | 1.52e17 (5%) | 0.958 | 0.489 | 16.95 |
| d12_baseline | 1.02e18 (34%) | 0.850 | 0.424 | 20.85 (2 runs) |
| d12_fs_fw (fineweb6) | 2.43e18 (81%) | 0.811 | 0.410 | 18.54 |
| d12_fs_fw70_fm30 | 2.43e18 (81%) | 0.639 | 0.403 | 23.91 |

Arithmetic raw traces (n=40), calculator used / first calculator result correct / correct: H4_700k 21/7/2, H5_short(void) 22/12/1, all runs with SmolTalk 0/0/0-3.

Data repetition (epoch counters): d12_fs_fw entered a 2nd FineWeb epoch at step 5447 (fineweb6 = 2.86B tokens, 9% repeated); d12_fs_fw70_fm30 entered a 2nd FineMath epoch at step 5231 (finemath 8 files = 0.82B tokens, 13% of its FineMath tokens repeated).
