# H3 — code in pretraining (d8 proxy, iso-FLOP), jobs 5247567 (fw100) / 5247566 (fw80_cp20)

Both: d8, 1920 steps x 256 x 1024 = 5.0e8 tokens (1.52e17 FLOPs), then the SAME SFT (gsm8k:4,mbpp:8,tinygsm:1,smoltalk:1 = baseline SFT), C_total 5.5% of B.

| run | arithmetic | gsm8k_easy | python_math | mbpp_easy | final | C_SFT | arith: uses calc. (raw n=40) | arith: copies operand | mbpp: valid syntax | mbpp: runs cleanly | hit 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| d8_fw100 | 1.0 | 3.4 | 18.0 | 1.1 | 5.88 | 1.3e+16 | - | 84% | 69% | 26% | 27% |
| d8_fw80_cp20 | 3.0 | 5.4 | 13.0 | 0.0 | 5.36 | 1.3e+16 | - | 74% | 73% | 30% | 28% |
| d12_baseline | 1.5 | 6.1 | 18.0 | 0.0 | 6.41 | 3.4e+16 | 0/40 | 74% | 60% | 24% | 20% |

Noise: val sampling alone = ±1.7 pts on the final score (95%); SFT rerun gap measured at 1.2 pts (B0_rep).

| | d8_fw100 | d8_fw80_cp20 |
|---|---|---|
| pretrain val bpb (own mixture's val, NOT comparable) | 1.1198 | 1.1179 |
| SFT held-out val bpb, step 0 (same data, comparable) | 0.958 | **0.837** |
| SFT held-out val bpb, end | 0.4869 | 0.4867 |
| mbpp runtime:TypeError / fails visible test / syntax:other | 25 / 22 / 20 | 28 / 27 / 17 |
