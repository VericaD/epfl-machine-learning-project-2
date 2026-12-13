| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_baseline__H5_short_fixed | 5.5 | 18.4 | 64.0 | 0.0 | 21.97 | 1.4e+17 | 26/40 | 20% | 58% | 21% | 15% |
| d12_baseline__H2_700k | 4.5 | 13.6 | 65.5 | 1.1 | 21.18 | 1.7e+17 | 0/40 | 22% | 68% | 34% | 9% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).
