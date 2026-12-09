| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_baseline | 1.5 | 6.1 | 18.0 | 0.0 | 6.41 | 3.4e+16 | 0/40 | 74% | 60% | 24% | 20% |
| d12_baseline__B0_rep | 1.5 | 3.4 | 16.0 | 0.0 | 5.23 | 3.4e+16 | - | 69% | 63% | 24% | 25% |
| d12_baseline__H1_tinygsm50k | 1.5 | 4.8 | 32.5 | 1.1 | 9.97 | 4.0e+16 | - | 58% | 73% | 23% | 20% |
| d12_baseline__H1_tinygsm200k | 2.0 | 4.8 | 45.0 | 0.0 | 12.94 | 6.9e+16 | - | 46% | 70% | 30% | 18% |
| d12_baseline__H2_metamath60k | 1.5 | 8.2 | 28.0 | 0.0 | 9.42 | 4.5e+16 | - | 54% | 62% | 19% | 14% |
| step0_base | 0.5 | 3.4 | 0.0 | 0.0 | 0.98 | 0.0e+00 | - | 82% | 13% | 0% | 100% |
| step25 | 9.5 | 2.0 | 5.0 | 0.0 | 4.14 | 1.0e+16 | - | 66% | 70% | 26% | 44% |
| step50 | 2.0 | 3.4 | 5.5 | 0.0 | 2.73 | 2.0e+16 | - | 84% | 62% | 21% | 65% |
| step75 | 2.0 | 5.4 | 17.5 | 0.0 | 6.24 | 3.0e+16 | - | 74% | 67% | 23% | 21% |
| step85 | 1.5 | 6.1 | 18.0 | 0.0 | 6.41 | 3.4e+16 | - | 74% | 60% | 24% | 20% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).
