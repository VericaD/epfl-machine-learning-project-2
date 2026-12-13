| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_fs_fw70_fm30__F_R_rep | 4.5 | 19.0 | 67.0 | 3.3 | 23.46 | 1.6e+17 | 0/40 | 18% | 85% | 44% | 7% |
| d12_fs_fw70_fm30__F_H4 | 10.0 | 15.6 | 72.0 | 3.3 | 25.24 | 1.4e+17 | 28/40 | 18% | 75% | 27% | 5% |
| d12_fs_fw70_fm30__F_H5 | 8.0 | 17.7 | 76.0 | 2.2 | 25.97 | 1.4e+17 | 34/40 | 20% | 53% | 25% | 6% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).
