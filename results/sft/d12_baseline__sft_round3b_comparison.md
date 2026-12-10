| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_baseline__H4_700k | 6.5 | 16.3 | 68.0 | 1.1 | 22.98 | 1.4e+17 | 23/40 | 23% | 66% | 34% | 9% |
| d12_baseline__H5_short | 7.5 | 12.2 | 63.0 | 1.1 | 20.96 | 1.4e+17 | 23/40 | 20% | 56% | 25% | 8% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).
