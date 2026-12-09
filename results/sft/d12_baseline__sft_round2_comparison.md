| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_baseline__R2_ref_rep | 3.0 | 4.1 | 47.5 | 1.1 | 13.92 | 6.9e+16 | 1/40 | 34% | 79% | 46% | 19% |
| d12_baseline__H1_tinygsm700k | 2.5 | 15.0 | 67.0 | 0.0 | 21.12 | 1.6e+17 | 0/40 | 52% | 79% | 35% | 14% |
| d12_baseline__H4_no_smoltalk | 3.5 | 5.4 | 52.0 | 0.0 | 15.24 | 4.3e+16 | 23/40 | 36% | 58% | 14% | 19% |
| d12_baseline__H2_metamath_on_ref | 3.0 | 10.2 | 40.0 | 1.1 | 13.58 | 8.0e+16 | 0/40 | 31% | 76% | 31% | 20% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).
