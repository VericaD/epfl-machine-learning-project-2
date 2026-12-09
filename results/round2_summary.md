# SFT round 2 (job 5248064, d12_baseline) + scale check (job 5248823, d8_fw100)

Reference = H1_tinygsm200k (round 1). R2_ref_rep = same mixture rerun.

| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d12_baseline__H1_tinygsm200k | 2.0 | 4.8 | 45.0 | 0.0 | 12.94 | 6.9e+16 | - | 46% | 70% | 30% | 18% |
| d12_baseline__R2_ref_rep | 3.0 | 4.1 | 47.5 | 1.1 | 13.92 | 6.9e+16 | 1/40 | 34% | 79% | 46% | 19% |
| d12_baseline__H1_tinygsm700k | 2.5 | 15.0 | 67.0 | 0.0 | 21.12 | 1.6e+17 | 0/40 | 52% | 79% | 35% | 14% |
| d12_baseline__H4_no_smoltalk | 3.5 | 5.4 | 52.0 | 0.0 | 15.24 | 4.3e+16 | 23/40 | 36% | 58% | 14% | 19% |
| d12_baseline__H2_metamath_on_ref | 3.0 | 10.2 | 40.0 | 1.1 | 13.58 | 8.0e+16 | 0/40 | 31% | 76% | 31% | 20% |
| d8_fw100__S_ref_on_d8 | 3.0 | 4.8 | 51.0 | 0.0 | 14.69 | 2.7e+16 | 5/40 | 54% | 71% | 31% | 29% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).

Arithmetic raw traces (n=40): first calculator result == reference: H4_no_smoltalk 9/40 (calculator used 23/40) but only 4/40 correct -> the model computes the right number, then keeps writing a GSM8K-style story and ends on another number. All other runs: <= 3/40.

tinygsm_700k = 679,132 rows = the whole TinyGSM shard of the catalog. SFT time on L40S: 200K mixture 9 min, 700K mixture 22 min.
