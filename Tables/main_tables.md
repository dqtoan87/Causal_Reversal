**TABLE 1. Learned contrasts and sign separation for the six primary comparisons.**

| Concept, features | Δ_M0 [0.42, 99.58%] | Δ_M2 [0.42, 99.58%] | Δ_M0 − Δ_M2 [0.42, 99.58%] | Refits with opposite signs, of 5,000 | Separated, validation fixed | Separated, all splits resampled | Separated, all splits, lesions ≥ 2.5 mm |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| Color variegation, tabular | +1.02 [0.01, 1.88] | −0.95 [−1.50, −0.51] | +1.97 [1.03, 2.80] | 4,981 | yes, unresolved | no | no, unresolved |
| Size, tabular | +0.65 [−0.25, 1.38] | −0.46 [−0.79, −0.07] | +1.12 [0.17, 1.76] | 4,818 | no | no | no |
| Lesion-skin contrast, tabular | +0.52 [−0.76, 1.60] | −1.50 [−2.17, −0.92] | +2.02 [0.82, 2.93] | 4,185 | no | no | yes |
| Color variegation, image | +1.64 [0.26, 2.33] | −0.66 [−1.24, −0.42] | +2.30 [1.10, 3.06] | 4,997 | yes | no, unresolved | yes |
| Size, image | +1.56 [0.55, 2.10] | −0.32 [−0.72, −0.16] | +1.89 [0.99, 2.52] | 5,000 | yes | yes | yes |
| Lesion-skin contrast, image | +1.01 [−0.63, 1.93] | −1.07 [−1.88, −0.73] | +2.09 [0.69, 3.13] | 4,519 | no | no | yes |

**TABLE 2. Plug-in tipping floors of the estimated lower endpoint for color variegation, under three estimates of *q*.**

| Features | Estimate of *q* | Δ̂_q | exp(−Δ̂_q) | Plug-in tipping floor *ŝ*∗ | Stability threshold *ŝ*₉₅ [Monte Carlo range] | Test log-loss |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| tabular | perceptron, Platt | 0.98 | 0.377 | 0.38 | 0.82 [0.80, 0.85] | 0.0058 |
| tabular | perceptron, isotonic, *q̂* ≥ 10⁻⁶ | 1.29 | 0.274 | 0.28 | 0.80 [0.76, 0.82] | 0.0060 |
| tabular | gradient boosting, Platt | 0.30 | 0.739 | 0.75 | 0.97 [0.96, 0.97] | 0.0074 |
| image | perceptron, Platt | 0.73 | 0.481 | 0.49 | 0.82 [0.81, 0.86] | 0.0071 |
| image | perceptron, isotonic, *q̂* ≥ 10⁻⁶ | 0.56 | 0.571 | 0.58 | 0.85 [0.84, 0.87] | 0.0071 |
| image | gradient boosting, Platt, PCA-64 | 0.15 | 0.860 | 0.87 | 1.00 [1.00, none] | 0.0075 |
