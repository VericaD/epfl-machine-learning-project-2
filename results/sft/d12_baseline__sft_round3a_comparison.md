| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_baseline__R3_ref_rep | 3.0 | 14.3 | 65.0 | 0.0 | 20.57 | 1.6e+17 | 0/40 | 42% | 85% | 45% | 16% |
| d12_baseline__H1_700k_x2 | 1.5 | 11.6 | 74.5 | 2.2 | 22.44 | 3.0e+17 | 0/40 | 50% | 85% | 52% | 14% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).
