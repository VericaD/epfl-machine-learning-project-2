| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_final__sft_parent | 8.5 | 21.8 | 69.5 | 2.2 | 25.49 | 2.7e+17 | 29/40 | 33% | 65% | 23% | 14% |
| d12_final__rl_m1e7_c1e7 | 29.0 | 29.3 | 68.5 | 2.2 | 32.24 | 2.7e+17 | 28/40 | 27% | 77% | 35% | 10% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).
