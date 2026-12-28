**TABLE S2. Stratum formula and sharp set on a known population.**

| Noise of the concept given the input | Floor | True ψ | Stratum formula [ψ_L, ψ_U] | Sharp set [ψ_L, ψ_U] | Lower endpoint with the weight sign reversed |
| ---: | ---: | ---: | --- | --- | ---: |
| 0.0 | 0.5 | +0.65 | [0.22, 1.63] | [0.22, 1.63] | +1.63 |
| 0.0 | 0.7 | +0.00 | [−0.22, 0.51] | [−0.22, 0.51] | +0.51 |
| 0.0 | 0.9 | −0.43 | [−0.50, −0.28] | [−0.50, −0.28] | −0.28 |
| 0.5 | 0.5 | +0.58 | [0.11, 1.53] | [0.19, 1.46] | +1.46 |
| 0.5 | 0.7 | −0.00 | [−0.24, 0.49] | [−0.20, 0.45] | +0.45 |
| 0.5 | 0.9 | −0.39 | [−0.46, −0.24] | [−0.45, −0.25] | −0.25 |
| 1.0 | 0.5 | +0.46 | [−0.06, 1.35] | [0.17, 1.12] | +1.12 |
| 1.0 | 0.7 | +0.00 | [−0.27, 0.46] | [−0.14, 0.34] | +0.34 |
| 1.0 | 0.9 | −0.30 | [−0.38, −0.17] | [−0.35, −0.20] | −0.20 |
| 2.0 | 0.5 | +0.29 | [−0.30, 1.11] | [0.12, 0.69] | +0.69 |
| 2.0 | 0.7 | +0.00 | [−0.30, 0.42] | [−0.08, 0.21] | +0.21 |
| 2.0 | 0.9 | −0.19 | [−0.28, −0.07] | [−0.22, −0.13] | −0.13 |

**TABLE S3. Validation of the identities.**

| Check | Setting | Result |
| --- | --- | --- |
| Proposition 1, learner gap and general offset | 5,000 and 2,000 random models; symbolic | errors below the test tolerance of 10⁻⁹; verified symbolically |
| Lemma 1, identity | 20,000 random models | max error 1.8 × 10⁻¹⁵; region agreement 1.000 |
| Proposition 1, Lemmas 1 and 2, symbolic | sympy, positive domain | all 20 checks verified |
| Lemma 2, log-linear likelihood ratio | 48 population learners | max coefficient error 1.1 × 10⁻¹⁶; reversal agreement 1.000 |
| Lemma 2, verification floor 0.5 | 48 population learners | max coefficient error 0.022; reversal agreement 1.000 |
| Phase diagram, population learner | 648 populations | 469 marginal association reversals; 470 learner coefficient reversals; agreement 647 of 648 (0.998) |
| Phase diagram, prediction from observables | 648 populations | sign agreement 0.995 |
| Phase diagram, finite-sample perceptron | 24 populations, 300,000 lesions each | sign agreement 1.000 |
| ISIC-2024 slope identity, joint model | five concepts | residual from −0.15 to +0.13 |

**TABLE S5. Proposition 2 in simulation.**

| Setting | Oracle set contains ψ | Plug-in set contains ψ | Sign certified, oracle / plug-in | Wrong sign certified |
| --- | ---: | ---: | --- | ---: |
| assumed floor at most the true one | 1.00 | 0.93 | 0.86 / 0.74 | 0.00 |
| assumed floor at most the true one, correlated concepts | 1.00 | 0.96 | 1.00 / 1.00 | 0.00 |
| assumed floor above the true one | 0.57 | 0.63 | 1.00 / 1.00 | 0.00 |

**TABLE S6. Stress test of Proposition 2.**

| Design | Floor | Setting-concept pairs | ψ ≤ 0 | Contains ψ: oracle / GBM / perceptron | Certifies a sign: oracle / GBM / perceptron | Wrong sign: oracle / GBM / perceptron |
| --- | --- | ---: | ---: | --- | --- | --- |
| positive disease effects | valid | 70 | 0 | 1.00 / 0.96 / 0.97 | 0.31 / 0.23 / 0.31 | 0.00 / 0.00 / 0.00 |
| positive disease effects | overstated | 50 | 0 | 0.52 / 0.72 / 0.58 | 0.80 / 0.70 / 0.84 | 0.00 / 0.00 / 0.00 |
| adversarial | valid | 70 | 42 | 1.00 / 0.96 / 0.99 | 0.14 / 0.10 / 0.11 | 0.00 / 0.00 / 0.00 |
| adversarial | overstated | 50 | 30 | 0.44 / 0.56 / 0.50 | 0.54 / 0.46 / 0.48 | 0.20 / 0.14 / 0.14 |

**TABLE S7. Semi-synthetic test of the plug-in set at the true floor.**

| Disease risk built from | Features | Estimate of *q* | Scenario | Mean ψ̂_L^ε minus oracle ψ_L | Contains ψ | Excludes zero | Oracle excludes zero | Excludes zero, oracle does not | Wrong sign | Tipping floor below oracle |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| perceptron | tabular | perceptron, Platt | positive target | −0.17 | 7 of 8 | 7 | 8 | 0 | 0 | 1 |
| perceptron | tabular | perceptron, Platt | near-zero target | −0.15 | 8 of 8 | 0 | 0 | 0 | 0 | 0 |
| perceptron | tabular | perceptron, Platt | negative target | −0.06 | 8 of 8 | 3 | 0 | 3 | 0 | 2 |
| perceptron | tabular | perceptron, isotonic | positive target | +0.06 | 5 of 8 | 8 | 8 | 0 | 0 | 4 |
| perceptron | tabular | perceptron, isotonic | near-zero target | −0.19 | 7 of 8 | 1 | 0 | 1 | 0 | 1 |
| perceptron | tabular | perceptron, isotonic | negative target | −0.06 | 7 of 8 | 3 | 0 | 3 | 0 | 2 |
| perceptron | tabular | gradient boosting, Platt | positive target | −0.31 | 8 of 8 | 5 | 8 | 0 | 0 | 0 |
| perceptron | tabular | gradient boosting, Platt | near-zero target | −0.13 | 8 of 8 | 0 | 0 | 0 | 0 | 2 |
| perceptron | tabular | gradient boosting, Platt | negative target | −0.00 | 7 of 8 | 1 | 0 | 1 | 0 | 2 |
| perceptron | image | perceptron, Platt | positive target | −0.23 | 7 of 8 | 4 | 8 | 0 | 0 | 0 |
| perceptron | image | perceptron, Platt | near-zero target | −0.08 | 8 of 8 | 0 | 0 | 0 | 0 | 2 |
| perceptron | image | perceptron, Platt | negative target | +0.02 | 7 of 8 | 2 | 0 | 2 | 0 | 0 |
| perceptron | image | perceptron, isotonic | positive target | −0.16 | 6 of 8 | 5 | 8 | 0 | 0 | 2 |
| perceptron | image | perceptron, isotonic | near-zero target | −0.10 | 8 of 8 | 0 | 0 | 0 | 0 | 2 |
| perceptron | image | perceptron, isotonic | negative target | −0.01 | 7 of 8 | 1 | 0 | 1 | 0 | 0 |
| perceptron | image | gradient boosting, Platt | positive target | −0.33 | 8 of 8 | 4 | 8 | 0 | 0 | 0 |
| perceptron | image | gradient boosting, Platt | near-zero target | −0.03 | 8 of 8 | 0 | 0 | 0 | 0 | 3 |
| perceptron | image | gradient boosting, Platt | negative target | +0.13 | 5 of 8 | 0 | 0 | 0 | 0 | 5 |
| gradient boosting | tabular | perceptron, Platt | positive target | −0.32 | 7 of 8 | 3 | 8 | 0 | 0 | 0 |
| gradient boosting | tabular | perceptron, Platt | near-zero target | −0.20 | 6 of 8 | 2 | 0 | 2 | 0 | 1 |
| gradient boosting | tabular | perceptron, Platt | negative target | −0.14 | 7 of 8 | 1 | 0 | 1 | 0 | 1 |
| gradient boosting | tabular | perceptron, isotonic | positive target | −0.43 | 6 of 8 | 3 | 8 | 0 | 0 | 0 |
| gradient boosting | tabular | perceptron, isotonic | near-zero target | −0.16 | 6 of 8 | 2 | 0 | 2 | 0 | 2 |
| gradient boosting | tabular | perceptron, isotonic | negative target | −0.06 | 6 of 8 | 0 | 0 | 0 | 0 | 2 |
| gradient boosting | tabular | gradient boosting, Platt | positive target | −0.51 | 6 of 8 | 3 | 8 | 0 | 0 | 0 |
| gradient boosting | tabular | gradient boosting, Platt | near-zero target | −0.01 | 5 of 8 | 3 | 0 | 3 | 0 | 4 |
| gradient boosting | tabular | gradient boosting, Platt | negative target | +0.18 | 4 of 8 | 0 | 0 | 0 | 0 | 5 |
| gradient boosting | image | perceptron, Platt | positive target | −0.08 | 8 of 8 | 6 | 8 | 0 | 0 | 2 |
| gradient boosting | image | perceptron, Platt | near-zero target | +0.03 | 8 of 8 | 0 | 0 | 0 | 0 | 5 |
| gradient boosting | image | perceptron, Platt | negative target | +0.11 | 6 of 8 | 0 | 0 | 0 | 0 | 3 |
| gradient boosting | image | perceptron, isotonic | positive target | −0.30 | 7 of 8 | 4 | 8 | 0 | 0 | 0 |
| gradient boosting | image | perceptron, isotonic | near-zero target | −0.00 | 8 of 8 | 0 | 0 | 0 | 0 | 5 |
| gradient boosting | image | perceptron, isotonic | negative target | +0.17 | 4 of 8 | 0 | 0 | 0 | 0 | 6 |
| gradient boosting | image | gradient boosting, Platt | positive target | −0.35 | 6 of 8 | 4 | 8 | 0 | 0 | 0 |
| gradient boosting | image | gradient boosting, Platt | near-zero target | +0.02 | 6 of 8 | 2 | 0 | 2 | 0 | 5 |
| gradient boosting | image | gradient boosting, Platt | negative target | +0.23 | 4 of 8 | 0 | 0 | 0 | 0 | 8 |

**TABLE S8. Lesion-level slope of the learner gap in the semi-synthetic designs.**

| Disease risk built from | Features | Slope on log ĝ, perceptron: median [range] | Gradient boosting: median [range] | Slope on true log g: median |
| --- | --- | --- | --- | ---: |
| perceptron | tabular | 0.83 [0.60, 1.00] | 1.35 [1.03, 1.96] | 0.80 |
| perceptron | image | 0.97 [0.67, 1.40] | 0.98 [0.66, 1.46] | 0.67 |
| gradient boosting | tabular | 0.76 [0.63, 0.94] | 1.35 [0.96, 1.98] | 0.74 |
| gradient boosting | image | 0.95 [0.60, 1.58] | 0.96 [0.53, 1.68] | 0.68 |

**TABLE S9. Semi-synthetic test with the floor violated where verification is rarest.**

| Features | Construction | Containment rate | Sign certified | Wrong sign certified |
| --- | --- | ---: | ---: | ---: |
| tabular | oracle, true nuisances | 0.75 | 0.42 | 0.00 |
| tabular | perceptron, Platt | 0.92 | 0.46 | 0.00 |
| tabular | perceptron, isotonic | 0.62 | 0.46 | 0.00 |
| tabular | gradient boosting, Platt | 0.92 | 0.25 | 0.00 |
| image | oracle, true nuisances | 0.50 | 0.50 | 0.00 |
| image | perceptron, Platt | 0.75 | 0.33 | 0.00 |
| image | perceptron, isotonic | 0.67 | 0.38 | 0.00 |
| image | gradient boosting, Platt | 0.79 | 0.21 | 0.00 |

**TABLE S10. Learned contrasts under seven concept definitions.**

| Family | Concept | tertile | quartile | quintile | median | slope | within-patient slope | rank slope |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tabular | Color variegation | +1.02 / −0.95 | +1.23 / −1.08 | +1.42 / −1.16 | +0.72 / −0.71 | +0.61 / −0.37 | +0.69 / −0.19 | +1.55 / −1.41 |
| Tabular | Size | +0.65 / −0.46 | +0.90 / −0.54 | +1.08 / −0.59 | +0.42 / −0.33 | +0.65 / −0.06 | +0.70 / −0.04 | +1.13 / −0.69 |
| Tabular | Lesion-skin contrast | +0.52 / −1.50 | +0.71 / −1.66 | +0.86 / −1.74 | +0.34 / −1.14 | +0.38 / −0.64 | +0.52 / −0.42 | +0.88 / −2.20 |
| Image | Color variegation | +1.64 / −0.66 | +1.85 / −0.75 | +1.97 / −0.81 | +1.21 / −0.49 | +0.75 / −0.27 | +0.69 / −0.16 | +2.40 / −0.98 |
| Image | Size | +1.56 / −0.32 | +1.92 / −0.37 | +2.14 / −0.40 | +1.12 / −0.23 | +0.78 / −0.02 | +0.66 / +0.01 | +2.47 / −0.47 |
| Image | Lesion-skin contrast | +1.01 / −1.07 | +1.16 / −1.23 | +1.27 / −1.32 | +0.76 / −0.79 | +0.51 / −0.49 | +0.56 / −0.34 | +1.55 / −1.60 |
| Linear probe | Color variegation | +0.48 / −0.68 | +0.54 / −0.78 | +0.59 / −0.83 | +0.37 / −0.50 | +0.24 / −0.27 | +0.29 / −0.14 | +0.71 / −1.01 |
| Linear probe | Size | +0.67 / −0.23 | +0.81 / −0.27 | +0.90 / −0.30 | +0.48 / −0.16 | +0.41 / +0.01 | +0.40 / +0.04 | +1.07 / −0.34 |
| Linear probe | Lesion-skin contrast | +0.04 / −1.22 | +0.08 / −1.36 | +0.14 / −1.44 | +0.01 / −0.92 | +0.10 / −0.52 | +0.20 / −0.36 | +0.12 / −1.81 |
| Fine-tuned | Color variegation | +1.12 / −2.70 | +1.31 / −3.22 | +1.45 / −3.57 | +0.80 / −1.88 | +0.63 / −1.04 | +0.75 / −0.29 | +1.66 / −4.19 |
| Fine-tuned | Size | +1.57 / −0.23 | +1.94 / −0.27 | +2.22 / −0.33 | +1.11 / −0.10 | +1.06 / +0.62 | +1.02 / +0.73 | +2.55 / −0.30 |
| Fine-tuned | Lesion-skin contrast | +0.11 / −6.76 | +0.29 / −7.33 | +0.53 / −7.50 | +0.003 / −5.14 | +0.41 / −2.62 | +0.64 / −1.55 | +0.34 / −9.80 |

**TABLE S11. Learned contrasts under two other summaries of the output.**

| Features | Concept | Median logit, Δ_M0 / Δ_M2 | Mean probability, log ratio, Δ_M0 / Δ_M2 | Opposite signs, percent of 2,000 resamples: mean logit / median logit / mean probability |
| --- | --- | --- | --- | --- |
| tabular | Color variegation | +0.94 / −0.98 | +0.76 / −0.43 | 100.0 / 100.0 / 100.0 |
| tabular | Size | +0.58 / −0.49 | +0.65 / −0.21 | 100.0 / 100.0 / 100.0 |
| tabular | Lesion-skin contrast | +0.42 / −1.50 | +0.44 / −0.74 | 99.8 / 99.4 / 99.9 |
| tabular | Asymmetry | −0.25 / +1.37 | +0.19 / +0.67 | 97.0 / 95.0 / 5.9 |
| tabular | Border irregularity | −0.23 / +1.52 | +0.42 / +0.76 | 86.7 / 89.1 / 0.0 |
| image | Color variegation | +2.08 / −0.41 | +0.69 / −0.26 | 100.0 / 100.0 / 100.0 |
| image | Size | +1.86 / −0.19 | +1.08 / −0.13 | 100.0 / 100.0 / 100.0 |
| image | Lesion-skin contrast | +1.35 / −0.74 | +0.20 / −0.46 | 100.0 / 100.0 / 92.0 |
| image | Asymmetry | −0.62 / +0.73 | +0.04 / +0.46 | 99.7 / 99.7 / 44.1 |
| image | Border irregularity | −0.18 / +0.80 | +0.48 / +0.51 | 69.0 / 79.3 / 0.0 |

**TABLE S14. Representation diagnostics after fine-tuning.**

| Diagnostic | Concept | M0 | M2 | Seeds with opposite sign |
| --- | --- | ---: | ---: | ---: |
| Common readout, recorded-label risk | Color variegation | +0.404 | +0.454 | 0 of 3 |
| Common readout, recorded-label risk | Lesion-skin contrast | +0.278 | +0.324 | 0 of 3 |
| Common readout, recorded-label risk | Asymmetry | −0.050 | −0.040 | 0 of 3 |
| Common readout, recorded-label risk | Border irregularity | +0.061 | +0.088 | 0 of 3 |
| Common readout, verified-lesion risk | Color variegation | −0.139 | −0.166 | 0 of 3 |
| Common readout, verified-lesion risk | Lesion-skin contrast | −0.181 | −0.212 | 0 of 3 |
| Common readout, verified-lesion risk | Asymmetry | +0.130 | +0.122 | 0 of 3 |
| Common readout, verified-lesion risk | Border irregularity | +0.141 | +0.124 | 0 of 3 |
| Layer-3 shift, output change | Color variegation | +0.035 | +0.027 | 0 of 3 |
| Layer-3 shift, output change | Lesion-skin contrast | +0.037 | −0.027 | 3 of 3 |
| Layer-3 shift, output change | Asymmetry | −0.003 | +0.037 | 2 of 3 |
| Layer-3 shift, output change | Border irregularity | +0.001 | +0.046 | 2 of 3 |

**TABLE S15. Head swap on fine-tuned encoders.**

| Concept | Encoder M0, head M0 | Encoder M0, head M2 | Encoder M2, head M0 | Encoder M2, head M2 | Head effect [seed range] | Encoder effect [seed range] | Seeds where sign follows the head |
| --- | ---: | ---: | ---: | ---: | --- | --- | ---: |
| Color variegation | +0.08 | −3.10 | +0.01 | −2.98 | −3.08 [−3.42, −2.74] | +0.03 [−0.29, 0.40] | 3 of 5 |
| Size | +0.14 | −2.01 | +0.08 | −0.98 | −1.61 [−1.89, −1.34] | +0.48 [0.22, 0.89] | 5 of 5 |
| Lesion-skin contrast | −0.01 | −3.78 | −0.09 | −5.72 | −4.70 [−5.18, −4.17] | −1.01 [−1.42, −0.57] | 1 of 5 |
| Asymmetry | +0.04 | +3.43 | +0.11 | +5.91 | +4.60 [4.17, 5.10] | +1.28 [0.81, 1.64] | 1 of 5 |
| Border irregularity | +0.10 | +3.44 | +0.15 | +6.66 | +4.92 [4.50, 5.41] | +1.64 [1.19, 1.99] | 1 of 5 |

**TABLE S16. Learned contrasts of the frozen-feature learners for all five concepts, validation set fixed.**

| Block | Concept | Features | Δ_M0 [interval] | Δ_M2 [interval] | Δ_M0 − Δ_M2 [95%] | Same-sign resamples | Separated at 0.42 and 99.58% |
| --- | --- | --- | --- | --- | --- | ---: | --- |
| Primary | Color variegation | tabular | +1.02 [0.01, 1.88] | −0.95 [−1.50, −0.51] | +1.97 [1.23, 2.57] | 19 of 5,000 | unresolved (yes in the full set) |
| Primary | Size | tabular | +0.65 [−0.25, 1.38] | −0.46 [−0.79, −0.07] | +1.12 [0.37, 1.55] | 182 of 5,000 | no |
| Primary | Lesion-skin contrast | tabular | +0.52 [−0.76, 1.60] | −1.50 [−2.17, −0.92] | +2.02 [1.09, 2.68] | 815 of 5,000 | no |
| Primary | Color variegation | image | +1.64 [0.26, 2.33] | −0.66 [−1.24, −0.42] | +2.30 [1.36, 2.81] | 3 of 5,000 | yes |
| Primary | Size | image | +1.56 [0.55, 2.10] | −0.32 [−0.72, −0.16] | +1.89 [1.17, 2.35] | 0 of 5,000 | yes |
| Primary | Lesion-skin contrast | image | +1.01 [−0.63, 1.93] | −1.07 [−1.88, −0.73] | +2.09 [1.00, 2.78] | 481 of 5,000 | no |
| Secondary | Asymmetry | tabular | −0.29 [−1.28, 0.72] | +1.36 [0.99, 1.91] | −1.65 [−2.60, −0.84] | 1,518 of 5,000 | outside the family |
| Secondary | Border irregularity | tabular | −0.19 [−1.26, 0.86] | +1.51 [1.12, 2.09] | −1.71 [−2.73, −0.84] | 1,875 of 5,000 | outside the family |
| Secondary | Asymmetry | image | −0.50 [−0.97, 0.62] | +1.09 [0.90, 1.68] | −1.59 [−2.20, −0.71] | 1,651 of 5,000 | outside the family |
| Secondary | Border irregularity | image | −0.09 [−0.63, 1.04] | +1.18 [0.96, 1.80] | −1.27 [−1.93, −0.36] | 3,341 of 5,000 | outside the family |

**TABLE S17. Learned contrasts with the clipped and the direct output logit.**

| Features | Learner | Share at the cap | Concept | Δ, clipped / direct | Share at the cap, lower / upper tertile |
| --- | --- | ---: | --- | --- | --- |
| tabular | M0 | 0.08 percent | Color variegation | +1.02 / +1.02 | 0.2 / 0.0 percent |
| tabular | M0 | 0.08 percent | Size | +0.65 / +0.65 | 0.1 / 0.1 percent |
| tabular | M0 | 0.08 percent | Lesion-skin contrast | +0.52 / +0.52 | 0.1 / 0.1 percent |
| tabular | M0 | 0.08 percent | Asymmetry | −0.29 / −0.29 | 0.0 / 0.2 percent |
| tabular | M0 | 0.08 percent | Border irregularity | −0.19 / −0.19 | 0.1 / 0.2 percent |
| tabular | M2 | 0.00 percent | Color variegation | −0.95 / −0.95 | 0.0 / 0.0 percent |
| tabular | M2 | 0.00 percent | Size | −0.46 / −0.46 | 0.0 / 0.0 percent |
| tabular | M2 | 0.00 percent | Lesion-skin contrast | −1.50 / −1.50 | 0.0 / 0.0 percent |
| tabular | M2 | 0.00 percent | Asymmetry | +1.36 / +1.36 | 0.0 / 0.0 percent |
| tabular | M2 | 0.00 percent | Border irregularity | +1.51 / +1.51 | 0.0 / 0.0 percent |
| image | M0 | 11.41 percent | Color variegation | +1.64 / +1.77 | 15.3 / 7.3 percent |
| image | M0 | 11.41 percent | Size | +1.56 / +1.68 | 13.7 / 7.9 percent |
| image | M0 | 11.41 percent | Lesion-skin contrast | +1.01 / +1.08 | 13.6 / 7.9 percent |
| image | M0 | 11.41 percent | Asymmetry | −0.50 / −0.58 | 8.7 / 13.4 percent |
| image | M0 | 11.41 percent | Border irregularity | −0.09 / −0.15 | 9.3 / 12.7 percent |
| image | M2 | 0.00 percent | Color variegation | −0.66 / −0.66 | 0.0 / 0.0 percent |
| image | M2 | 0.00 percent | Size | −0.32 / −0.32 | 0.0 / 0.0 percent |
| image | M2 | 0.00 percent | Lesion-skin contrast | −1.07 / −1.07 | 0.0 / 0.0 percent |
| image | M2 | 0.00 percent | Asymmetry | +1.09 / +1.09 | 0.0 / 0.0 percent |
| image | M2 | 0.00 percent | Border irregularity | +1.18 / +1.18 | 0.0 / 0.0 percent |

**TABLE S18. Primary bootstrap with direct logits and with M2 trained without indeterminate biopsies.**

| Features | Concept | Version | Δ_M0 interval | Δ_M2 interval | Gap, 95% interval | Quantile-separated | Monte Carlo resamples reproducing the label |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| tabular | Color variegation | clipped logit (Table 1) | [0.01, 1.88] | [−1.50, −0.51] | [1.23, 2.57] | yes | 0.72 |
| tabular | Color variegation | M2 without indeterminate | [0.01, 1.88] | [−1.80, −0.61] | [1.43, 2.79] | yes | 0.71 |
| tabular | Size | clipped logit (Table 1) | [−0.25, 1.38] | [−0.79, −0.07] | [0.37, 1.55] | no | 1.00 |
| tabular | Size | M2 without indeterminate | [−0.25, 1.38] | [−1.08, −0.16] | [0.53, 1.73] | no | 1.00 |
| tabular | Lesion-skin contrast | clipped logit (Table 1) | [−0.76, 1.60] | [−2.17, −0.92] | [1.09, 2.68] | no | 1.00 |
| tabular | Lesion-skin contrast | M2 without indeterminate | [−0.76, 1.60] | [−2.57, −1.09] | [1.38, 2.96] | no | 1.00 |
| tabular | Asymmetry | clipped logit (Table S16) | [−1.28, 0.72] | [0.99, 1.91] | [−2.60, −0.84] | outside the family | not applicable |
| tabular | Asymmetry | M2 without indeterminate | [−1.28, 0.72] | [1.13, 2.26] | [−2.83, −1.09] | outside the family | not applicable |
| tabular | Border irregularity | clipped logit (Table S16) | [−1.26, 0.86] | [1.12, 2.09] | [−2.73, −0.84] | outside the family | not applicable |
| tabular | Border irregularity | M2 without indeterminate | [−1.26, 0.86] | [1.25, 2.45] | [−2.97, −1.10] | outside the family | not applicable |
| image | Color variegation | clipped logit (Table 1) | [0.26, 2.33] | [−1.24, −0.42] | [1.36, 2.81] | yes | 1.00 |
| image | Color variegation | direct logit | [0.15, 3.43] | [−1.24, −0.42] | [1.28, 3.63] | yes | 1.00 |
| image | Color variegation | M2 without indeterminate | [0.26, 2.33] | [−1.27, −0.45] | [1.40, 2.83] | yes | 1.00 |
| image | Size | clipped logit (Table 1) | [0.55, 2.10] | [−0.72, −0.16] | [1.17, 2.35] | yes | 1.00 |
| image | Size | direct logit | [0.55, 2.82] | [−0.72, −0.16] | [1.19, 2.85] | yes | 1.00 |
| image | Size | M2 without indeterminate | [0.55, 2.10] | [−0.73, −0.18] | [1.19, 2.32] | yes | 1.00 |
| image | Lesion-skin contrast | clipped logit (Table 1) | [−0.63, 1.93] | [−1.88, −0.73] | [1.00, 2.78] | no | 1.00 |
| image | Lesion-skin contrast | direct logit | [−0.96, 2.94] | [−1.88, −0.73] | [0.79, 3.46] | no | 1.00 |
| image | Lesion-skin contrast | M2 without indeterminate | [−0.63, 1.93] | [−1.93, −0.79] | [1.05, 2.83] | no | 1.00 |
| image | Asymmetry | clipped logit (Table S16) | [−0.97, 0.62] | [0.90, 1.68] | [−2.20, −0.71] | outside the family | not applicable |
| image | Asymmetry | direct logit | [−1.54, 0.86] | [0.90, 1.68] | [−2.74, −0.51] | outside the family | not applicable |
| image | Asymmetry | M2 without indeterminate | [−0.97, 0.62] | [0.94, 1.73] | [−2.25, −0.74] | outside the family | not applicable |
| image | Border irregularity | clipped logit (Table S16) | [−0.63, 1.04] | [0.96, 1.80] | [−1.93, −0.36] | outside the family | not applicable |
| image | Border irregularity | direct logit | [−1.05, 1.33] | [0.96, 1.80] | [−2.36, −0.11] | outside the family | not applicable |
| image | Border irregularity | M2 without indeterminate | [−0.63, 1.04] | [1.01, 1.86] | [−2.00, −0.42] | outside the family | not applicable |

**TABLE S20. Lesion-weighted and patient-weighted primary contrasts.**

| Concept | Features | Learner | Lesion-weighted Δ (Table 1) | Patient-weighted Δ | Leave one patient out, range | Patients in lower / upper tertile | Share of the tertile from the ten most-imaged patients, lower / upper |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Color variegation | tabular | M0 | +1.02 | +0.86 | [0.95, 1.04] | 208 / 208 | 29 / 20 percent |
| Color variegation | tabular | M2 | −0.95 | −0.58 | [−0.97, −0.93] | 208 / 208 | 29 / 20 percent |
| Color variegation | image | M0 | +1.64 | +1.09 | [1.59, 1.69] | 208 / 208 | 29 / 20 percent |
| Color variegation | image | M2 | −0.66 | −0.54 | [−0.68, −0.63] | 208 / 208 | 29 / 20 percent |
| Size | tabular | M0 | +0.65 | +0.81 | [0.60, 0.69] | 208 / 207 | 25 / 25 percent |
| Size | tabular | M2 | −0.46 | −0.24 | [−0.48, −0.45] | 208 / 207 | 25 / 25 percent |
| Size | image | M0 | +1.56 | +1.31 | [1.43, 1.60] | 208 / 207 | 25 / 25 percent |
| Size | image | M2 | −0.32 | −0.23 | [−0.34, −0.31] | 208 / 207 | 25 / 25 percent |
| Lesion-skin contrast | tabular | M0 | +0.52 | +0.07 | [0.43, 0.56] | 207 / 208 | 30 / 21 percent |
| Lesion-skin contrast | tabular | M2 | −1.50 | −1.10 | [−1.53, −1.46] | 207 / 208 | 30 / 21 percent |
| Lesion-skin contrast | image | M0 | +1.01 | +0.39 | [0.90, 1.07] | 207 / 208 | 30 / 21 percent |
| Lesion-skin contrast | image | M2 | −1.07 | −0.96 | [−1.10, −1.04] | 207 / 208 | 30 / 21 percent |

**TABLE S21. Seed and patient-resampling variability of the primary contrasts.**

| Features | Concept | Contrast | SD between seeds, same resample | SD of single-seed replicates | Share of variance from seeds | 0.42 to 99.58% quantile interval, single seed | 0.42 to 99.58% quantile interval, three-seed average | Label, single / three-seed |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |
| tabular | Color variegation | Δ_M0 | 0.28 | 0.42 | 0.43 | [−0.15, 2.08] | [0.01, 1.88] | 95 percent only / 0.42 percent (unresolved) |
| tabular | Color variegation | Δ_M2 | 0.09 | 0.20 | 0.19 | [−1.54, −0.46] | [−1.50, −0.51] | 95 percent only / 0.42 percent (unresolved) |
| tabular | Size | Δ_M0 | 0.23 | 0.36 | 0.41 | [−0.36, 1.53] | [−0.25, 1.38] | no / no |
| tabular | Size | Δ_M2 | 0.07 | 0.15 | 0.19 | [−0.83, −0.03] | [−0.79, −0.07] | no / no |
| tabular | Lesion-skin contrast | Δ_M0 | 0.27 | 0.49 | 0.31 | [−0.92, 1.68] | [−0.76, 1.60] | no / no |
| tabular | Lesion-skin contrast | Δ_M2 | 0.11 | 0.25 | 0.21 | [−2.24, −0.90] | [−2.17, −0.92] | no / no |
| image | Color variegation | Δ_M0 | 0.20 | 0.44 | 0.22 | [0.10, 2.40] | [0.26, 2.33] | 0.42 percent / 0.42 percent |
| image | Color variegation | Δ_M2 | 0.15 | 0.20 | 0.58 | [−1.37, −0.31] | [−1.24, −0.42] | 0.42 percent / 0.42 percent |
| image | Size | Δ_M0 | 0.16 | 0.33 | 0.25 | [0.38, 2.14] | [0.55, 2.10] | 0.42 percent / 0.42 percent |
| image | Size | Δ_M2 | 0.11 | 0.14 | 0.67 | [−0.81, −0.10] | [−0.72, −0.16] | 0.42 percent / 0.42 percent |
| image | Lesion-skin contrast | Δ_M0 | 0.25 | 0.54 | 0.20 | [−0.79, 2.00] | [−0.63, 1.93] | no / no |
| image | Lesion-skin contrast | Δ_M2 | 0.20 | 0.27 | 0.56 | [−2.01, −0.61] | [−1.88, −0.73] | no / no |

**TABLE S22. One-seed joint bootstrap intervals for the frozen-feature families.**

| Features | Concept | Δ_M0: estimate, 95% / 0.42 to 99.58% | Δ_M2: estimate, 95% / 0.42 to 99.58% | Calibrated Δ_M0 / Δ_M2, 95% | Signs separated, 95% / 0.42 to 99.58% |
| --- | --- | --- | --- | --- | --- |
| tabular | Color variegation | +1.02, [0.11, 1.77] / [−0.15, 2.08] | −0.95, [−1.37, −0.59] / [−1.54, −0.46] | [0.10, 1.58] / [−1.30, −0.59] | yes / no |
| tabular | Size | +0.65, [−0.13, 1.27] / [−0.36, 1.53] | −0.46, [−0.71, −0.13] / [−0.83, −0.03] | [−0.12, 1.11] / [−0.68, −0.13] | no / no |
| tabular | Lesion-skin contrast | +0.52, [−0.56, 1.35] / [−0.92, 1.68] | −1.50, [−2.00, −1.03] / [−2.24, −0.90] | [−0.50, 1.21] / [−1.86, −1.06] | no / no |
| tabular | Asymmetry | −0.29, [−1.35, 0.81] / [−1.71, 1.19] | +1.36, [0.96, 1.95] / [0.83, 2.15] | [−1.18, 0.73] / [0.99, 1.79] | no / outside the family |
| tabular | Border irregularity | −0.19, [−1.33, 0.95] / [−1.72, 1.36] | +1.51, [1.08, 2.14] / [0.94, 2.38] | [−1.19, 0.84] / [1.11, 1.96] | no / outside the family |
| image | Color variegation | +1.64, [0.44, 2.13] / [0.10, 2.40] | −0.66, [−1.21, −0.42] / [−1.37, −0.31] | [0.17, 0.82] / [−0.59, −0.25] | yes / yes |
| image | Size | +1.56, [0.69, 1.97] / [0.38, 2.14] | −0.32, [−0.70, −0.16] / [−0.81, −0.10] | [0.27, 0.77] / [−0.33, −0.10] | yes / yes |
| image | Lesion-skin contrast | +1.01, [−0.40, 1.69] / [−0.79, 2.00] | −1.07, [−1.79, −0.76] / [−2.01, −0.61] | [−0.17, 0.64] / [−0.91, −0.44] | no / no |
| image | Asymmetry | −0.50, [−1.06, 0.69] / [−1.33, 1.05] | +1.09, [0.80, 1.79] / [0.66, 2.00] | [−0.39, 0.28] / [0.47, 0.90] | no / outside the family |
| image | Border irregularity | −0.09, [−0.71, 1.11] / [−0.98, 1.42] | +1.18, [0.87, 1.90] / [0.70, 2.13] | [−0.26, 0.45] / [0.50, 0.96] | no / outside the family |

**TABLE S23. Sign separation and plug-in tipping floor with all three splits resampled.**

| Features | Concept | Signs separated, one seed per replicate: train and test / all three splits | Estimate of *q* | Point tipping floor | Stability threshold, all three splits resampled | Restricted test subset, point floor at the 1st / 5th / 10th percentile | Joint count at *s* = 0.7 / 0.8 / 0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tabular | Color variegation | 95 percent only / 95 percent only | perceptron, Platt | 0.38 | 0.82 | 0.72 / none / none | 883 / 940 / 977 of 1,000 |
| tabular | Color variegation | 95 percent only / 95 percent only | perceptron, isotonic | 0.28 | 0.80 | 0.66 / none / none | 896 / 956 / 974 of 1,000 |
| tabular | Color variegation | 95 percent only / 95 percent only | gradient boosting, Platt | 0.75 | 0.97 | 0.79 / 0.84 / 0.88 | 83 / 174 / 380 of 1,000 |
| tabular | Size | no / no | perceptron, Platt | 0.54 | none | 0.72 / 0.73 / 0.76 | 664 / 805 / 886 of 1,000 |
| tabular | Size | no / no | perceptron, isotonic | 0.43 | 1.00 | 0.65 / 0.66 / 0.69 | 728 / 841 / 898 of 1,000 |
| tabular | Size | no / no | gradient boosting, Platt | 0.74 | 0.97 | 0.75 / 0.76 / 0.79 | 97 / 182 / 405 of 1,000 |
| tabular | Lesion-skin contrast | no / no | perceptron, Platt | 0.61 | none | none / none / none | 541 / 656 / 740 of 1,000 |
| tabular | Lesion-skin contrast | no / no | perceptron, isotonic | 0.51 | none | none / none / none | 541 / 656 / 745 of 1,000 |
| tabular | Lesion-skin contrast | no / no | gradient boosting, Platt | 0.85 | 0.99 | 0.91 / 0.98 / 1.00 | 19 / 61 / 188 of 1,000 |
| image | Color variegation | 0.42 percent / 95 percent only (unresolved) | perceptron, Platt | 0.49 | 0.82 | 0.71 / 0.95 / 0.86 | 794 / 931 / 981 of 1,000 |
| image | Color variegation | 0.42 percent / 95 percent only (unresolved) | perceptron, isotonic | 0.58 | 0.85 | 0.77 / 0.98 / 0.90 | 559 / 881 / 984 of 1,000 |
| image | Color variegation | 0.42 percent / 95 percent only (unresolved) | gradient boosting, Platt | 0.87 | 1.00 | 0.93 / 0.99 / 0.96 | 1 / 14 / 119 of 1,000 |
| image | Size | 0.42 percent / 0.42 percent | perceptron, Platt | 0.50 | 0.76 | 0.61 / 0.62 / 0.56 | 880 / 974 / 998 of 1,000 |
| image | Size | 0.42 percent / 0.42 percent | perceptron, isotonic | 0.57 | 0.79 | 0.65 / 0.67 / 0.61 | 674 / 960 / 999 of 1,000 |
| image | Size | 0.42 percent / 0.42 percent | gradient boosting, Platt | 0.83 | 0.99 | 0.86 / 0.86 / 0.83 | 0 / 23 / 230 of 1,000 |
| image | Lesion-skin contrast | no / no | perceptron, Platt | 0.64 | none | 0.97 / none / none | 328 / 544 / 747 of 1,000 |
| image | Lesion-skin contrast | no / no | perceptron, isotonic | 0.72 | none | 1.00 / none / none | 133 / 376 / 673 of 1,000 |
| image | Lesion-skin contrast | no / no | gradient boosting, Platt | 0.96 | none | none / none / none | 0 / 1 / 12 of 1,000 |

**TABLE S24. Monte Carlo resolution of the labels with all three splits resampled.**

| Features | Concept | Label, all three splits resampled | 0.42 to 99.58% quantile interval of Δ_M0 | Monte Carlo resamples reproducing this label | Replicates in each 0.42% tail |
| --- | --- | --- | --- | ---: | ---: |
| tabular | Color variegation | 95 percent only | [−0.38, 2.22] | 0.99 | 4 |
| tabular | Size | no | [−0.35, 1.53] | 1.00 | 4 |
| tabular | Lesion-skin contrast | no | [−1.00, 1.80] | 1.00 | 4 |
| image | Color variegation | 95 percent only | [−0.01, 2.29] | 0.57 | 4 |
| image | Size | 0.42 percent | [0.34, 2.10] | 1.00 | 4 |
| image | Lesion-skin contrast | no | [−0.91, 1.92] | 1.00 | 4 |

**TABLE S25. Endpoints that decide sign separation with all three splits resampled, full release and lesions of at least 2.5 mm.**

| Features | Concept | Full release: Δ_M0, 0.42% quantile / Δ_M2, 99.58% quantile | Separated | Label reproduced, percent | Lesions ≥ 2.5 mm: Δ_M0, 0.42% quantile / Δ_M2, 99.58% quantile | Separated | Label reproduced, percent |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| tabular | Color variegation | −0.38 / −0.39 | no | 98.6 | +1.31 / +0.01 | no, unresolved | 61.3 |
| tabular | Size | −0.35 / +0.02 | no | 100.0 | +1.54 / +0.28 | no | 100.0 |
| tabular | Lesion-skin contrast | −1.00 / −0.67 | no | 100.0 | +0.13 / −0.70 | yes | 99.4 |
| image | Color variegation | −0.01 / −0.31 | no, unresolved | 56.9 | +1.54 / −0.26 | yes | 100.0 |
| image | Size | +0.34 / −0.09 | yes | 99.9 | +1.30 / −0.12 | yes | 100.0 |
| image | Lesion-skin contrast | −0.91 / −0.61 | no | 100.0 | +0.98 / −0.50 | yes | 100.0 |

**TABLE S26. Primary comparisons under half-sampling of patients, descriptive intervals.**

| Features | Concept | Δ_M0, rescaled 2.5 to 97.5% interval | Δ_M2, rescaled 2.5 to 97.5% interval | Half-samples with opposite signs of Δ_M0 and Δ_M2 |
| --- | --- | --- | --- | ---: |
| tabular | Color variegation | [0.71, 1.74] | [−1.20, −0.64] | 292 of 300 |
| tabular | Size | [0.42, 1.25] | [−0.70, −0.27] | 269 of 300 |
| tabular | Lesion-skin contrast | [−0.09, 1.19] | [−1.86, −1.12] | 254 of 300 |
| image | Color variegation | [1.26, 2.41] | [−0.88, −0.45] | 300 of 300 |
| image | Size | [1.17, 2.13] | [−0.41, −0.16] | 300 of 300 |
| image | Lesion-skin contrast | [0.42, 1.98] | [−1.46, −0.81] | 282 of 300 |

**TABLE S27. Monte Carlo audit of the primary three-seed bootstrap.**

| Features | Concept | Replicates | Quantile-separated | Monte Carlo resamples reproducing the label | Monte Carlo SE of endpoints, Δ_M0 lower / upper, Δ_M2 lower / upper | Resolved at the Monte Carlo resolution |
| --- | --- | ---: | --- | ---: | --- | --- |
| tabular | Color variegation | 5,000 | yes | 0.72 | 0.018 / 0.032, 0.016 / 0.014 | no |
| tabular | Size | 5,000 | no | 1.00 | 0.018 / 0.025, 0.008 / 0.009 | yes |
| tabular | Lesion-skin contrast | 5,000 | no | 1.00 | 0.049 / 0.051, 0.018 / 0.025 | yes |
| image | Color variegation | 5,000 | yes | 1.00 | 0.026 / 0.024, 0.017 / 0.013 | yes |
| image | Size | 5,000 | yes | 1.00 | 0.019 / 0.018, 0.012 / 0.005 | yes |
| image | Lesion-skin contrast | 5,000 | no | 1.00 | 0.033 / 0.066, 0.017 / 0.014 | yes |

**TABLE S28. Center of the refitted contrasts, reflected intervals and the learner gap.**

| Features | Concept | Δ_M0: point / mean / median | Δ_M0, reflected interval | Δ_M2: point / mean / median | Δ_M2, reflected interval | Gap, 0.42 to 99.58% quantile interval | Replicates with opposite signs |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| tabular | Color variegation | +1.02 / +0.93 / +0.92 | [0.15, 2.03] | −0.95 / −0.96 / −0.96 | [−1.40, −0.40] | [1.03, 2.80] | 4,981 of 5,000 |
| tabular | Size | +0.65 / +0.56 / +0.56 | [−0.07, 1.56] | −0.46 / −0.41 / −0.40 | [−0.85, −0.13] | [0.17, 1.76] | 4,818 of 5,000 |
| tabular | Lesion-skin contrast | +0.52 / +0.42 / +0.42 | [−0.55, 1.81] | −1.50 / −1.48 / −1.47 | [−2.07, −0.82] | [0.82, 2.93] | 4,185 of 5,000 |
| tabular | Asymmetry | −0.29 / −0.26 / −0.25 | [−1.62, 1.06] | +1.36 / +1.43 / +1.42 | [0.63, 1.85] | [−2.97, −0.55] | 3,482 of 5,000 |
| tabular | Border irregularity | −0.19 / −0.18 / −0.18 | [−1.56, 1.28] | +1.51 / +1.58 / +1.57 | [0.73, 2.06] | [−3.08, −0.54] | 3,125 of 5,000 |
| image | Color variegation | +1.64 / +1.32 / +1.34 | [0.95, 3.02] | −0.66 / −0.78 / −0.77 | [−0.90, −0.07] | [1.10, 3.06] | 4,997 of 5,000 |
| image | Size | +1.56 / +1.34 / +1.34 | [1.03, 2.57] | −0.32 / −0.40 / −0.40 | [−0.49, 0.07] | [0.99, 2.52] | 5,000 of 5,000 |
| image | Lesion-skin contrast | +1.01 / +0.67 / +0.67 | [0.09, 2.65] | −1.07 / −1.24 / −1.23 | [−1.41, −0.27] | [0.69, 3.13] | 4,519 of 5,000 |
| image | Asymmetry | −0.50 / −0.19 / −0.20 | [−1.90, 0.26] | +1.09 / +1.26 / +1.25 | [0.33, 1.40] | [−2.49, −0.44] | 3,349 of 5,000 |
| image | Border irregularity | −0.09 / +0.20 / +0.20 | [−1.51, 0.75] | +1.18 / +1.35 / +1.34 | [0.39, 1.51] | [−2.20, −0.11] | 1,659 of 5,000 |

**TABLE S29. Tests of alternative explanations for the learner reversal.**

| Check | Setting | Result |
| --- | --- | --- |
| Size-matched control, color variegation | tabular; recorded negatives from all / manually tagged without linked histopathology / biopsied lesions; validation drawn per arm | +1.22 [0.60, 2.14] / −0.79 [−1.21, −0.38] / −0.94 [−1.12, −0.70]; positive in 20 / 0 / 0 of 20 |
| Size-matched control, color variegation | image; same three sources | +0.59 [0.31, 0.90] / −0.82 [−1.05, −0.58] / −0.63 [−0.81, −0.40]; positive in 20 / 0 / 0 of 20 |
| Size-matched control with a shared validation set, τ_pool(*v*), biopsied − random training negatives | tabular; random / biopsied validation negatives | color variegation −1.97 [−2.14, −1.81] / −1.24 [−1.29, −1.18]; size −1.28 [−1.43, −1.14] / −0.68 [−0.73, −0.63]; positive random arm and negative biopsied arm in 20 of 20 replicates in each |
| Size-matched control with a shared validation set, τ_pool(*v*), biopsied − random training negatives | image; random / biopsied validation negatives | color variegation −1.25 [−1.36, −1.15] / −1.09 [−1.18, −1.00]; size −1.15 [−1.25, −1.04] / −0.86 [−0.92, −0.81]; positive random arm and negative biopsied arm in 20 of 20 replicates in each |
| Selection dose on training only; replicate-specific validation shared across doses | tabular; 320 expected recorded negatives; three primary concepts | τ̂(1, −1) −4.72 to −2.59; sign change in 60 of 60 replicates; descriptive slope ratio 0.99 to 1.14 |
| Selection dose on training only; replicate-specific validation shared across doses | image; 320 expected recorded negatives; three primary concepts, ridge conditional mean | τ̂(1, −1) −3.04 to −1.11; sign change in 60 of 60 replicates; descriptive slope ratio 0.88 to 1.10 |
| Selection dose with more recorded negatives; validation negatives and batch size also change | tabular; color variegation | 1,000: τ̂ −3.95 [−4.17, −3.72], sign change in 20 of 20, mean crosses zero, ratio 0.93; 3,000: τ̂ −3.69 [−3.90, −3.47], sign change in 19 of 20, mean crosses zero, ratio 0.86 |
| Selection dose with more recorded negatives; validation negatives and batch size also change | image; color variegation | 1,000: τ̂ −1.60 [−1.78, −1.44], sign change in 18 of 20, mean crosses zero, ratio 0.78; 3,000: τ̂ −1.79 [−2.05, −1.51], sign change in 8 of 20, mean does not cross zero, ratio 0.91 |
| Biopsied against random training negatives, predicted shift | tabular; five concepts | sign 5 of 5; calibration slope 1.38 |
| Biopsied against random training negatives, predicted shift | image; five concepts | sign 5 of 5; calibration slope 0.53 |
| Proposition 1, lesion-level gap on log ĝ | tabular; calibrated; least squares in 200 joint resamples; split-sample diagnostic in 100 other resamples, least squares on log ĝ_A / instrumented | 0.89 [0.67, 1.09]; 0.98 [0.72, 1.20] / 1.33 [1.01, 1.69] |
| Proposition 1, lesion-level gap on log ĝ | image; calibrated; least squares in 200 joint resamples; split-sample diagnostic in 100 other resamples, least squares on log ĝ_A / instrumented | 0.86 [0.66, 1.08]; 0.98 [0.72, 1.28] / 1.32 [0.92, 1.75] |
| Overlap sensitivity, color variegation, common tabular σ̂ | tabular; Δ_M0 against Δ_M2 | 1st percentile +0.35 against −1.04; 5th percentile −0.05 against −1.27; 10th percentile −0.13 against −1.31 |
| Overlap sensitivity, color variegation, common tabular σ̂ | image; Δ_M0 against Δ_M2 | 1st percentile +0.78 against −0.70; 5th percentile +0.13 against −0.81; 10th percentile +0.34 against −0.84 |
| PAD-UFES-20 learners | six symptoms / image color | smaller M2 point contrast in 6 of 6 symptoms, each with opposite signs in at most 4 percent of resamples / +2.06 [1.47, 2.84] to +0.70 [0.22, 1.23] |

**TABLE S30. Size-matched control, 20 replicates per arm.**

| Features | Concept | Recorded negatives from all lesions | Recorded negatives, manually tagged without linked histopathology | Biopsied recorded negatives (M2) |
| --- | --- | --- | --- | --- |
| tabular | Color variegation | +1.22 [0.60, 2.14], 20 of 20 positive | −0.79 [−1.21, −0.38], 0 of 20 positive | −0.94 [−1.12, −0.70], 0 of 20 positive |
| tabular | Size | +0.95 [0.42, 1.60], 20 of 20 positive | −0.11 [−0.46, 0.21], 6 of 20 positive | −0.41 [−0.55, −0.18], 0 of 20 positive |
| tabular | Lesion-skin contrast | +0.46 [−0.18, 1.11], 18 of 20 positive | −1.95 [−2.45, −1.34], 0 of 20 positive | −1.54 [−1.78, −1.29], 0 of 20 positive |
| tabular | Asymmetry | −0.19 [−1.00, 0.38], 8 of 20 positive | +1.88 [1.35, 2.27], 20 of 20 positive | +1.38 [1.08, 1.72], 20 of 20 positive |
| tabular | Border irregularity | +0.04 [−0.74, 0.68], 13 of 20 positive | +2.14 [1.59, 2.52], 20 of 20 positive | +1.56 [1.26, 1.90], 20 of 20 positive |
| image | Color variegation | +0.59 [0.31, 0.90], 20 of 20 positive | −0.82 [−1.05, −0.58], 0 of 20 positive | −0.63 [−0.81, −0.40], 0 of 20 positive |
| image | Size | +0.78 [0.35, 1.02], 20 of 20 positive | −0.28 [−0.47, −0.11], 0 of 20 positive | −0.34 [−0.46, −0.16], 0 of 20 positive |
| image | Lesion-skin contrast | +0.01 [−0.48, 0.28], 12 of 20 positive | −1.50 [−2.05, −1.01], 0 of 20 positive | −0.98 [−1.32, −0.67], 0 of 20 positive |
| image | Asymmetry | +0.31 [−0.18, 0.83], 17 of 20 positive | +1.58 [1.06, 2.13], 20 of 20 positive | +1.01 [0.71, 1.36], 20 of 20 positive |
| image | Border irregularity | +0.60 [−0.11, 1.18], 18 of 20 positive | +1.76 [1.16, 2.35], 20 of 20 positive | +1.07 [0.78, 1.46], 20 of 20 positive |

**TABLE S31. Size-matched control with a shared validation set, 20 replicates.**

| Features | Concept | Validation negatives | Training negatives random / manually tagged / biopsied: mean (positive replicates) | Paired effect, biopsied − random [95% bootstrap interval of the mean] | Replicates with positive random-arm and negative biopsied-arm contrasts |
| --- | --- | --- | --- | --- | ---: |
| tabular | Color variegation | random | +1.12 (20) / −0.75 (0) / −0.85 (0) | −1.97 [−2.14, −1.81] | 20 |
| tabular | Color variegation | biopsied | +0.27 (20) / −0.77 (0) / −0.96 (0) | −1.24 [−1.29, −1.18] | 20 |
| tabular | Size | random | +0.96 (20) / −0.09 (5) / −0.32 (0) | −1.28 [−1.43, −1.14] | 20 |
| tabular | Size | biopsied | +0.27 (20) / −0.19 (1) / −0.41 (0) | −0.68 [−0.73, −0.63] | 20 |
| tabular | Lesion-skin contrast | random | +0.29 (15) / −1.77 (0) / −1.44 (0) | −1.73 [−1.90, −1.56] | 15 |
| tabular | Lesion-skin contrast | biopsied | +0.16 (20) / −1.24 (0) / −1.54 (0) | −1.70 [−1.75, −1.63] | 20 |
| tabular | Asymmetry | random | −0.06 (9) / +1.83 (20) / +1.37 (20) | +1.43 [1.23, 1.63] | 0 |
| tabular | Asymmetry | biopsied | −0.02 (8) / +1.30 (20) / +1.46 (20) | +1.48 [1.42, 1.54] | 0 |
| tabular | Border irregularity | random | +0.20 (14) / +2.09 (20) / +1.55 (20) | +1.34 [1.14, 1.56] | 0 |
| tabular | Border irregularity | biopsied | +0.04 (14) / +1.45 (20) / +1.62 (20) | +1.58 [1.51, 1.65] | 0 |
| image | Color variegation | random | +0.61 (20) / −0.76 (0) / −0.64 (0) | −1.25 [−1.36, −1.15] | 20 |
| image | Color variegation | biopsied | +0.43 (20) / −0.80 (0) / −0.66 (0) | −1.09 [−1.18, −1.00] | 20 |
| image | Size | random | +0.80 (20) / −0.17 (3) / −0.34 (0) | −1.15 [−1.25, −1.04] | 20 |
| image | Size | biopsied | +0.51 (20) / −0.32 (0) / −0.35 (0) | −0.86 [−0.92, −0.81] | 20 |
| image | Lesion-skin contrast | random | +0.13 (15) / −1.55 (0) / −0.98 (0) | −1.12 [−1.24, −0.99] | 15 |
| image | Lesion-skin contrast | biopsied | +0.21 (18) / −1.30 (0) / −1.01 (0) | −1.22 [−1.36, −1.10] | 18 |
| image | Asymmetry | random | +0.14 (13) / +1.68 (20) / +0.98 (20) | +0.84 [0.68, 0.99] | 0 |
| image | Asymmetry | biopsied | −0.07 (4) / +1.30 (20) / +1.01 (20) | +1.09 [0.94, 1.23] | 0 |
| image | Border irregularity | random | +0.40 (16) / +1.91 (20) / +1.05 (20) | +0.64 [0.45, 0.83] | 0 |
| image | Border irregularity | biopsied | +0.06 (11) / +1.42 (20) / +1.08 (20) | +1.01 [0.84, 1.17] | 0 |

**TABLE S32. Attributes of the training pools of recorded negatives in the size-matched controls.**

| Attribute | All recorded negatives | Manually tagged, no linked histopathology | Biopsied |
| --- | ---: | ---: | ---: |
| Lesions | 241,263 | 12,271 | 400 |
| Patients | 623 | 547 | 284 |
| Diameter below 2.5 mm | 2,436 (1.0%) | 2,376 (19.4%) | 60 (15.0%) |
| White light | 75,667 (31.4%) | 3,405 (27.7%) | 161 (40.2%) |
| Site 1 | 15,066 (6.2%) | 908 (7.4%) | 10 (2.5%) |
| Site 2 | 59,755 (24.8%) | 988 (8.1%) | 56 (14.0%) |
| Site 3 | 5,813 (2.4%) | 96 (0.8%) | 10 (2.5%) |
| Site 4 | 27,177 (11.3%) | 4,705 (38.3%) | 85 (21.2%) |
| Site 5 | 84,253 (34.9%) | 3,740 (30.5%) | 154 (38.5%) |
| Site 6 | 42,912 (17.8%) | 1,789 (14.6%) | 81 (20.2%) |
| Site 7 | 6,287 (2.6%) | 45 (0.4%) | 4 (1.0%) |
| Color variegation, lower tertile | 76,861 (31.9%) | 2,137 (17.4%) | 57 (14.2%) |
| Color variegation, upper tertile | 83,187 (34.5%) | 7,623 (62.1%) | 294 (73.5%) |
| Size, lower tertile | 78,562 (32.6%) | 3,161 (25.8%) | 77 (19.2%) |
| Size, upper tertile | 81,553 (33.8%) | 7,066 (57.6%) | 269 (67.2%) |
| Lesion-skin contrast, lower tertile | 76,926 (31.9%) | 1,339 (10.9%) | 58 (14.5%) |
| Lesion-skin contrast, upper tertile | 84,327 (35.0%) | 8,466 (69.0%) | 295 (73.8%) |

**TABLE S33. Effect of the source of training negatives with a shared validation set, and the two predictions.**

| Features | Arm | Concept | Offset | Count benchmark | Effect, random validation negatives | Absolute error, offset / count benchmark | Effect, biopsied validation negatives | Absolute error, offset / count benchmark |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: | --- |
| tabular | biopsied | Color variegation | −1.55 | −1.56 | −1.97 | 0.42 / **0.41** | −1.24 | **0.31** / 0.33 |
| tabular | biopsied | Size | −0.63 | −1.21 | −1.28 | 0.65 / **0.07** | −0.68 | **0.05** / 0.53 |
| tabular | biopsied | Lesion-skin contrast | −1.76 | −1.53 | −1.73 | **0.03** / 0.20 | −1.70 | **0.06** / 0.16 |
| tabular | tagged | Color variegation | −2.82 | −1.19 | −1.87 | 0.94 / **0.68** | −1.04 | 1.78 / **0.15** |
| tabular | tagged | Size | −2.27 | −0.77 | −1.04 | 1.22 / **0.28** | −0.46 | 1.80 / **0.30** |
| tabular | tagged | Lesion-skin contrast | −2.82 | −1.75 | −2.06 | 0.76 / **0.31** | −1.41 | 1.42 / **0.35** |
| image | biopsied | Color variegation | −1.57 | −1.56 | −1.25 | 0.32 / **0.31** | −1.09 | 0.48 / **0.47** |
| image | biopsied | Size | −1.09 | −1.21 | −1.15 | **0.06** / 0.07 | −0.86 | **0.23** / 0.35 |
| image | biopsied | Lesion-skin contrast | −1.66 | −1.53 | −1.12 | 0.55 / **0.42** | −1.22 | 0.44 / **0.31** |
| image | tagged | Color variegation | −1.19 | −1.19 | −1.37 | 0.18 / **0.18** | −1.23 | 0.04 / **0.04** |
| image | tagged | Size | −0.83 | −0.77 | −0.98 | **0.14** / 0.21 | −0.83 | **0.00** / 0.06 |
| image | tagged | Lesion-skin contrast | −1.37 | −1.75 | −1.68 | 0.32 / **0.07** | −1.51 | **0.14** / 0.24 |
| tabular | both | mean absolute error, six cells |  |  |  | 0.67 / **0.32** |  | 0.90 / **0.30** |
| image | both | mean absolute error, six cells |  |  |  | 0.26 / **0.21** |  | **0.22** / 0.25 |

**TABLE S34. Observed and predicted shift of the learned contrast from the random arm, calibrated learners.**

| Features | Arm | Concept | Observed shift from random arm | Offset | Offset, calibrated ĝ, three seeds | Count benchmark | Absolute error, offset / count benchmark |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| tabular | biopsied | Color variegation | −2.19 | −1.55 | −1.47 | −1.56 | 0.64 / **0.62** |
| tabular | biopsied | Size | −1.32 | −0.63 | −0.66 | −1.21 | 0.69 / **0.11** |
| tabular | biopsied | Lesion-skin contrast | −2.04 | −1.76 | −1.59 | −1.53 | **0.28** / 0.51 |
| tabular | biopsied | Asymmetry | +1.60 | +0.99 | +0.93 | +1.17 | 0.61 / **0.43** |
| tabular | biopsied | Border irregularity | +1.60 | +1.13 | +1.07 | +1.15 | 0.46 / **0.45** |
| tabular | tagged | Color variegation | −2.07 | −2.82 | −2.70 | −1.19 | **0.75** / 0.88 |
| tabular | tagged | Size | −1.02 | −2.27 | −2.15 | −0.77 | 1.25 / **0.25** |
| tabular | tagged | Lesion-skin contrast | −2.56 | −2.82 | −2.78 | −1.75 | **0.26** / 0.81 |
| tabular | tagged | Asymmetry | +2.12 | +1.98 | +1.95 | +1.29 | **0.14** / 0.83 |
| tabular | tagged | Border irregularity | +2.23 | +1.79 | +1.79 | +1.39 | **0.45** / 0.85 |
| image | biopsied | Color variegation | −1.01 | −1.57 | −1.00 | −1.56 | 0.56 / **0.55** |
| image | biopsied | Size | −0.90 | −1.09 | −0.69 | −1.21 | **0.20** / 0.32 |
| image | biopsied | Lesion-skin contrast | −0.88 | −1.66 | −1.03 | −1.53 | 0.78 / **0.65** |
| image | biopsied | Asymmetry | +0.66 | +1.44 | +0.87 | +1.17 | 0.77 / **0.51** |
| image | biopsied | Border irregularity | +0.51 | +1.35 | +0.80 | +1.15 | 0.84 / **0.64** |
| image | tagged | Color variegation | −1.20 | −1.19 | −0.98 | −1.19 | 0.01 / **0.00** |
| image | tagged | Size | −0.84 | −0.83 | −0.69 | −0.77 | **0.01** / 0.07 |
| image | tagged | Lesion-skin contrast | −1.40 | −1.37 | −1.13 | −1.75 | **0.03** / 0.35 |
| image | tagged | Asymmetry | +1.24 | +1.14 | +0.94 | +1.29 | 0.10 / **0.05** |
| image | tagged | Border irregularity | +1.20 | +1.09 | +0.91 | +1.39 | **0.11** / 0.19 |

**TABLE S35. Selection dose on training lesions only.**

| Features, selected concept | Expected recorded negatives | Mean raw Δ at η = −1 / −0.5 / 0 / +0.5 / +1 | Observed slope [range] | Predicted slope | Observed over predicted [95% interval] | τ̂(1, −1) [95% interval] | Replicates changing sign | Calibrated τ̂(1, −1) |
| --- | ---: | --- | --- | ---: | --- | --- | ---: | ---: |
| tabular, color variegation | 320 | +2.79 / +2.12 / +1.19 / +0.03 / −1.32 | −2.06 [−2.39, −1.43] | −2.09 | 0.99 [0.94, 1.04] | −4.10 [−4.35, −3.83] | 20 of 20 | −2.86 |
| tabular, color variegation | 1,000 | +2.97 / +2.14 / +1.06 / +0.30 / −0.98 | −1.94 [−2.25, −1.62] | −2.09 | 0.93 [0.89, 0.97] | −3.95 [−4.17, −3.72] | 20 of 20 | −2.50 |
| tabular, color variegation | 3,000 | +2.97 / +1.90 / +1.15 / +0.33 / −0.72 | −1.79 [−2.14, −1.41] | −2.09 | 0.86 [0.81, 0.90] | −3.69 [−3.90, −3.47] | 19 of 20 | −2.27 |
| tabular, size | 320 | +2.25 / +1.93 / +1.07 / +0.21 / −0.34 | −1.38 [−1.80, −0.94] | −1.38 | 1.00 [0.92, 1.08] | −2.59 [−2.78, −2.40] | 20 of 20 | −1.40 |
| tabular, lesion-skin contrast | 320 | +2.74 / +1.58 / +0.66 / −0.66 / −1.99 | −2.34 [−2.80, −1.98] | −2.05 | 1.14 [1.09, 1.20] | −4.72 [−4.99, −4.47] | 20 of 20 | −3.33 |
| image, color variegation | 320 | +1.49 / +1.12 / +0.64 / −0.03 / −0.76 | −1.13 [−1.33, −0.93] | −1.03 | 1.10 [1.05, 1.15] | −2.26 [−2.37, −2.14] | 20 of 20 | −1.81 |
| image, color variegation | 1,000 | +1.32 / +0.87 / +0.48 / +0.08 / −0.29 | −0.80 [−1.15, −0.54] | −1.03 | 0.78 [0.71, 0.85] | −1.60 [−1.78, −1.44] | 18 of 20 | −1.26 |
| image, color variegation | 3,000 | +1.81 / +1.32 / +0.93 / +0.25 / +0.03 | −0.93 [−1.38, −0.38] | −1.03 | 0.91 [0.78, 1.03] | −1.79 [−2.05, −1.51] | 8 of 20 | −1.09 |
| image, size | 320 | +1.02 / +0.92 / +0.79 / +0.03 / −0.09 | −0.63 [−0.89, −0.41] | −0.71 | 0.88 [0.79, 0.98] | −1.11 [−1.25, −0.99] | 20 of 20 | −0.90 |
| image, lesion-skin contrast | 320 | +1.57 / +0.98 / +0.19 / −1.01 / −1.47 | −1.61 [−1.86, −1.38] | −1.46 | 1.10 [1.06, 1.15] | −3.04 [−3.17, −2.91] | 20 of 20 | −2.21 |

**TABLE S36. Dose slopes of all five concepts under the training-only dose.**

| Features | Selected concept | Color variegation | Size | Lesion-skin contrast | Asymmetry | Border irregularity |
| --- | --- | --- | --- | --- | --- | --- |
| tabular | Color variegation | −2.06 / −2.09 | −1.38 / −1.45 | −1.44 / −1.40 | +0.75 / +0.82 | +0.60 / +0.65 |
| tabular | Size | −1.18 / −1.06 | −1.38 / −1.38 | −0.56 / −0.61 | +0.24 / +0.31 | −0.11 / −0.05 |
| tabular | Lesion-skin contrast | −1.50 / −1.40 | −0.63 / −0.84 | −2.34 / −2.05 | +1.26 / +1.19 | +1.29 / +1.18 |
| image | Color variegation | −1.13 / −1.03 | −0.63 / −0.67 | −1.32 / −1.08 | +0.98 / +0.64 | +0.98 / +0.59 |
| image | Size | −0.44 / −0.54 | −0.63 / −0.71 | −0.25 / −0.42 | +0.11 / +0.27 | −0.07 / +0.10 |
| image | Lesion-skin contrast | −1.25 / −1.11 | −0.67 / −0.65 | −1.61 / −1.46 | +1.24 / +0.93 | +1.27 / +0.93 |

**TABLE S37. Effects of the selection dose against the neutral rule η = 0.**

| Features | Selected concept | Expected recorded negatives | Replicates with Δ > 0 at η = 0 | τ̂(0.5, 0) [95% bootstrap interval]; positive to negative | τ̂(1, 0) [95% bootstrap interval]; positive to negative |
| --- | --- | ---: | ---: | --- | --- |
| tabular | Color variegation | 320 | 20 of 20 | −1.16 [−1.31, −1.01]; 10 of 20 | −2.51 [−2.68, −2.34]; 20 of 20 |
| tabular | Color variegation | 1,000 | 20 of 20 | −0.75 [−0.89, −0.61]; 5 of 20 | −2.03 [−2.21, −1.86]; 20 of 20 |
| tabular | Color variegation | 3,000 | 20 of 20 | −0.82 [−0.98, −0.65]; 3 of 20 | −1.87 [−2.01, −1.72]; 19 of 20 |
| tabular | Size | 320 | 20 of 20 | −0.86 [−1.00, −0.71]; 4 of 20 | −1.41 [−1.56, −1.25]; 20 of 20 |
| tabular | Lesion-skin contrast | 320 | 20 of 20 | −1.32 [−1.48, −1.16]; 19 of 20 | −2.64 [−2.87, −2.39]; 20 of 20 |
| image | Color variegation | 320 | 20 of 20 | −0.66 [−0.79, −0.52]; 10 of 20 | −1.40 [−1.53, −1.27]; 20 of 20 |
| image | Color variegation | 1,000 | 17 of 20 | −0.40 [−0.59, −0.22]; 5 of 20 | −0.77 [−0.98, −0.56]; 15 of 20 |
| image | Color variegation | 3,000 | 20 of 20 | −0.68 [−0.99, −0.36]; 6 of 20 | −0.90 [−1.17, −0.65]; 8 of 20 |
| image | Size | 320 | 20 of 20 | −0.76 [−0.86, −0.66]; 10 of 20 | −0.88 [−0.98, −0.78]; 20 of 20 |
| image | Lesion-skin contrast | 320 | 16 of 20 | −1.20 [−1.33, −1.08]; 16 of 20 | −1.67 [−1.82, −1.50]; 16 of 20 |

**TABLE S38. Joint training-and-validation dose.**

| Features | Selected concept | Expected recorded negatives | Observed slope [range] | Prediction | Predicted slope [range] | Observed over predicted [95% interval] |
| --- | --- | ---: | --- | --- | --- | --- |
| tabular | Color variegation | 320 | −2.58 [−3.37, −2.01] | Bayes-optimal shift, concept in input | −2.09 [−2.09, −2.09] | 1.24 [1.16, 1.32] |
| tabular | Size | 320 | −1.80 [−2.26, −1.31] | Bayes-optimal shift, concept in input | −1.38 [−1.38, −1.38] | 1.31 [1.21, 1.40] |
| tabular | Lesion-skin contrast | 320 | −2.65 [−3.45, −2.23] | Bayes-optimal shift, concept in input | −2.05 [−2.05, −2.05] | 1.30 [1.23, 1.37] |
| tabular | Color variegation | 1,000 | −2.38 [−2.80, −1.97] | Bayes-optimal shift, concept in input | −2.09 [−2.09, −2.09] | 1.14 [1.09, 1.19] |
| tabular | Color variegation | 3,000 | −2.10 [−2.63, −1.63] | Bayes-optimal shift, concept in input | −2.09 [−2.09, −2.09] | 1.01 [0.95, 1.06] |
| image | Color variegation | 320 | −1.01 [−1.22, −0.85] | ridge conditional mean | −1.03 [−1.04, −1.02] | 0.99 [0.95, 1.03] |
| image | Color variegation | 320 | −1.01 [−1.22, −0.85] | perceptron conditional mean | −1.02 [−1.09, −0.93] | 0.99 [0.94, 1.05] |
| image | Size | 320 | −0.67 [−0.79, −0.54] | ridge conditional mean | −0.71 [−0.72, −0.70] | 0.94 [0.89, 0.98] |
| image | Size | 320 | −0.67 [−0.79, −0.54] | perceptron conditional mean | −0.68 [−0.72, −0.62] | 0.97 [0.92, 1.02] |
| image | Lesion-skin contrast | 320 | −1.41 [−1.63, −1.10] | ridge conditional mean | −1.46 [−1.48, −1.44] | 0.97 [0.91, 1.02] |
| image | Lesion-skin contrast | 320 | −1.41 [−1.63, −1.10] | perceptron conditional mean | −1.51 [−1.57, −1.45] | 0.93 [0.88, 0.98] |
| image | Color variegation | 1,000 | −0.71 [−1.10, −0.52] | ridge conditional mean | −1.03 [−1.04, −1.01] | 0.70 [0.64, 0.78] |
| image | Color variegation | 1,000 | −0.71 [−1.10, −0.52] | perceptron conditional mean | −1.01 [−1.05, −0.96] | 0.70 [0.64, 0.78] |
| image | Color variegation | 3,000 | −0.73 [−1.06, −0.35] | ridge conditional mean | −1.03 [−1.04, −1.01] | 0.72 [0.63, 0.80] |
| image | Color variegation | 3,000 | −0.73 [−1.06, −0.35] | perceptron conditional mean | −1.04 [−1.10, −1.00] | 0.70 [0.61, 0.79] |

**TABLE S39. Inclusion probabilities under sampling without replacement, recorded-negative training pool of 241,263 lesions, 320 draws.**

| Concept | η | Expected upper-tertile draws, nominal / actual / Monte Carlo | Predicted contrast change, nominal / actual |
| --- | ---: | --- | --- |
| Color variegation | −1.0 | 31.8 / 31.9 / 31.9 | +2.086 / +2.085 |
| Color variegation | +0.5 | 180.3 / 180.2 / 180.4 | −1.043 / −1.042 |
| Color variegation | +1.0 | 253.2 / 253.0 / 252.7 | −2.086 / −2.085 |
| Size | −1.0 | 58.3 / 58.3 / 58.0 | +1.384 / +1.384 |
| Size | +0.5 | 318.1 / 226.8 / 225.8 | −0.692 / −0.690 |
| Size | +1.0 | 320.0 / 317.2 / 317.0 | −1.384 / −1.374 |
| Lesion-skin contrast | −1.0 | 33.0 / 33.1 / 33.6 | +2.049 / +2.048 |
| Lesion-skin contrast | +0.5 | 186.4 / 186.3 / 186.7 | −1.024 / −1.024 |
| Lesion-skin contrast | +1.0 | 268.9 / 267.7 / 268.2 | −2.049 / −2.047 |

**TABLE S40. Selection dose under sampling without replacement.**

| Features | Selected concept | Calibrated slope, η in [−1, 1] [replicate range] | Raw slope | Predicted from input | Predicted if z_k observed | Crossing, observed / predicted | Concepts moving as predicted |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: |
| tabular | Color variegation | −2.58 [−3.19, −2.28] | −2.83 | −2.09 | −2.09 | 0.47 / 0.63 | 5 of 5 |
| tabular | Size | −1.90 [−2.19, −1.63] | −1.95 | −1.38 | −1.38 | 0.59 / 0.73 | 4 of 5 |
| tabular | Lesion-skin contrast | −2.51 [−3.03, −1.95] | −2.78 | −2.05 | −2.05 | 0.07 / 0.06 | 5 of 5 |
| image | Color variegation | −1.03 [−1.22, −0.90] | −1.15 | −1.03 | −2.09 | 0.43 / 0.52 | 5 of 5 |
| image | Size | −0.67 [−0.75, −0.57] | −0.74 | −0.71 | −1.38 | 0.51 / 0.87 | 3 of 5 |
| image | Lesion-skin contrast | −1.46 [−1.75, −1.26] | −1.74 | −1.46 | −2.05 | 0.07 / 0.08 | 5 of 5 |

**TABLE S41. Support of the selection dose for color variegation.**

| η | Effective sample size, share of pool | Share of selection weight in lower tertile | Share in upper tertile |
| ---: | ---: | ---: | ---: |
| −1.0 | 0.605 | 0.621 | 0.100 |
| −0.5 | 0.845 | 0.476 | 0.192 |
| 0.0 | 1.000 | 0.319 | 0.345 |
| 0.5 | 0.681 | 0.170 | 0.563 |
| 1.0 | 0.210 | 0.063 | 0.791 |
| 1.5 | 0.073 | 0.016 | 0.932 |
| 2.0 | 0.040 | 0.003 | 0.983 |
| 3.0 | 0.023 | 0.000 | 0.999 |

**TABLE S42. Tertile inclusion ratio of the designed dose against the release-level verification ratio.**

| Concept | Inclusion ratio, upper / lower tertile, at η = −1 / −0.5 / 0.5 / 1 | Uncapped ratio at η = 0.5 / 1 | Share of the pool at the cap, η = 1 | *B*_V, training pool | *B*_V, whole cohort |
| --- | --- | --- | ---: | ---: | ---: |
| Color variegation | 0.15 / 0.37 / 3.07 / 11.56 | 3.07 / 11.56 | 0.00 percent | 4.77 | 4.96 |
| Size | 0.39 / 0.59 / 5.54 / 334 | 358 / 8.4 × 10⁹ | 0.09 percent | 3.37 | 3.60 |
| Lesion-skin contrast | 0.16 / 0.38 / 3.14 / 14.71 | 3.14 / 14.75 | 0.00 percent | 4.64 | 4.93 |

**TABLE S43. Observed effects of the designed dose against the offset and the count benchmark.**

| Features | Selected concept | Doses | Observed mean effect [95%] | Offset | Count benchmark | Absolute error, offset / count benchmark | Replicates with the offset closer |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| tabular | Color variegation | −1 to 0 | −1.59 [−1.90, −1.27] | −2.09 | −1.91 | 0.49 / **0.32** | 9 of 20 |
| tabular | Color variegation | 0 to 0.5 | −1.16 [−1.31, −1.01] | −1.04 | −1.12 | 0.12 / **0.04** | 8 of 20 |
| tabular | Color variegation | 0 to 1 | −2.51 [−2.68, −2.34] | −2.09 | −2.45 | 0.42 / **0.06** | 4 of 20 |
| tabular | Size | −1 to 0 | −1.19 [−1.43, −0.97] | −1.38 | −0.94 | **0.20** / 0.25 | 11 of 20 |
| tabular | Size | 0 to 0.5 | −0.86 [−1.00, −0.71] | −0.69 | −1.71 | **0.17** / 0.86 | 17 of 20 |
| tabular | Size | 0 to 1 | −1.41 [−1.56, −1.25] | −1.38 | −5.81 | **0.03** / 4.40 | 20 of 20 |
| tabular | Lesion-skin contrast | −1 to 0 | −2.08 [−2.31, −1.84] | −2.05 | −1.83 | **0.03** / 0.25 | 11 of 20 |
| tabular | Lesion-skin contrast | 0 to 0.5 | −1.32 [−1.48, −1.16] | −1.02 | −1.14 | 0.30 / **0.18** | 5 of 20 |
| tabular | Lesion-skin contrast | 0 to 1 | −2.64 [−2.87, −2.39] | −2.05 | −2.69 | 0.59 / **0.05** | 4 of 20 |
| tabular | mean over the three concepts | −1 to 0 |  |  |  | 0.24 / 0.27 |  |
| tabular | mean over the three concepts | 0 to 0.5 |  |  |  | 0.19 / 0.36 |  |
| tabular | mean over the three concepts | 0 to 1 |  |  |  | 0.35 / 1.50 |  |
| image | Color variegation | −1 to 0 | −0.86 [−0.97, −0.74] | −1.03 | −1.91 | **0.17** / 1.05 | 20 of 20 |
| image | Color variegation | 0 to 0.5 | −0.66 [−0.79, −0.52] | −0.51 | −1.12 | **0.15** / 0.46 | 14 of 20 |
| image | Color variegation | 0 to 1 | −1.40 [−1.53, −1.27] | −1.03 | −2.45 | **0.37** / 1.05 | 17 of 20 |
| image | Size | −1 to 0 | −0.23 [−0.33, −0.13] | −0.71 | −0.94 | **0.48** / 0.71 | 20 of 20 |
| image | Size | 0 to 0.5 | −0.76 [−0.86, −0.66] | −0.35 | −1.71 | **0.41** / 0.95 | 18 of 20 |
| image | Size | 0 to 1 | −0.88 [−0.98, −0.78] | −0.71 | −5.81 | **0.17** / 4.93 | 20 of 20 |
| image | Lesion-skin contrast | −1 to 0 | −1.38 [−1.50, −1.24] | −1.46 | −1.83 | **0.09** / 0.45 | 17 of 20 |
| image | Lesion-skin contrast | 0 to 0.5 | −1.20 [−1.33, −1.08] | −0.73 | −1.14 | 0.47 / **0.06** | 3 of 20 |
| image | Lesion-skin contrast | 0 to 1 | −1.67 [−1.82, −1.50] | −1.46 | −2.69 | **0.20** / 1.02 | 18 of 20 |
| image | mean over the three concepts | −1 to 0 |  |  |  | 0.25 / 0.74 |  |
| image | mean over the three concepts | 0 to 0.5 |  |  |  | 0.34 / 0.49 |  |
| image | mean over the three concepts | 0 to 1 |  |  |  | 0.25 / 2.33 |  |

**TABLE S44. Predictions from the known rule by order of averaging and group of lesions.**

| Selected concept | Doses | Mean of the log, test lesions | Mean of the log, training pool | Log of the mean, test lesions | Log of the mean, training pool |
| --- | --- | ---: | ---: | ---: | ---: |
| Color variegation | −1 to 0 | −2.09 | −2.08 | −1.92 | −1.91 |
| Color variegation | 0 to 0.5 | −1.04 | −1.04 | −1.12 | −1.12 |
| Color variegation | 0 to 1 | −2.09 | −2.08 | −2.44 | −2.45 |
| Size | −1 to 0 | −1.38 | −1.30 | −0.97 | −0.94 |
| Size | 0 to 0.5 | −0.69 | −0.65 | −1.89 | −1.71 |
| Size | 0 to 1 | −1.38 | −1.30 | −6.08 | −5.81 |
| Lesion-skin contrast | −1 to 0 | −2.05 | −2.06 | −1.83 | −1.83 |
| Lesion-skin contrast | 0 to 0.5 | −1.02 | −1.03 | −1.13 | −1.14 |
| Lesion-skin contrast | 0 to 1 | −2.05 | −2.06 | −2.63 | −2.69 |

**TABLE S45. Sign of the mean contrast at a designed dose, predicted from the contrast at the neutral dose.**

| Selected concept, features | Dose η | Mean contrast at η = 0 | Mean contrast at η [95% interval] | Fits negative at η, of 20 | Predicted, offset | Predicted, count benchmark | Sign of the mean predicted: offset / count benchmark |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| Color variegation, tabular | −1 | +1.19 | +2.79 [2.52, 3.06] | 0 | +3.28 | +3.10 | yes / yes |
| Color variegation, tabular | 0.5 | +1.19 | +0.03 [−0.09, 0.15] | 10 | +0.15 | +0.07 | yes / yes |
| Color variegation, tabular | 1 | +1.19 | −1.32 [−1.45, −1.19] | 20 | −0.89 | −1.25 | yes / yes |
| Size, tabular | −1 | +1.07 | +2.25 [2.07, 2.44] | 0 | +2.45 | +2.01 | yes / yes |
| Size, tabular | 0.5 | +1.07 | +0.21 [0.06, 0.35] | 4 | +0.37 | −0.65 | yes / no |
| Size, tabular | 1 | +1.07 | −0.34 [−0.37, −0.31] | 20 | −0.31 | −4.74 | yes / yes |
| Lesion-skin contrast, tabular | −1 | +0.66 | +2.74 [2.55, 2.94] | 0 | +2.71 | +2.49 | yes / yes |
| Lesion-skin contrast, tabular | 0.5 | +0.66 | −0.66 [−0.83, −0.49] | 19 | −0.37 | −0.49 | yes / yes |
| Lesion-skin contrast, tabular | 1 | +0.66 | −1.99 [−2.18, −1.77] | 20 | −1.39 | −2.03 | yes / yes |
| Color variegation, image | −1 | +0.64 | +1.49 [1.39, 1.59] | 0 | +1.66 | +2.55 | yes / yes |
| Color variegation, image | 0.5 | +0.64 | −0.03 [−0.14, 0.09] | 10 | +0.12 | −0.49 | no / yes |
| Color variegation, image | 1 | +0.64 | −0.76 [−0.84, −0.69] | 20 | −0.39 | −1.81 | yes / yes |
| Size, image | −1 | +0.79 | +1.02 [0.90, 1.16] | 0 | +1.50 | +1.73 | yes / yes |
| Size, image | 0.5 | +0.79 | +0.03 [−0.02, 0.08] | 10 | +0.44 | −0.92 | yes / no |
| Size, image | 1 | +0.79 | −0.09 [−0.11, −0.07] | 20 | +0.08 | −5.02 | no / yes |
| Lesion-skin contrast, image | −1 | +0.19 | +1.57 [1.51, 1.63] | 0 | +1.65 | +2.02 | yes / yes |
| Lesion-skin contrast, image | 0.5 | +0.19 | −1.01 [−1.15, −0.87] | 20 | −0.54 | −0.95 | yes / yes |
| Lesion-skin contrast, image | 1 | +0.19 | −1.47 [−1.59, −1.35] | 20 | −1.27 | −2.50 | yes / yes |
| cells with the sign of the mean predicted, of 18 |  |  |  |  | 16 | 16 |  |
| the same among the 15 cells whose interval excludes zero |  |  |  |  | 14 | 14 |  |
| changes of sign from η = 0 predicted, of 9 observed |  |  |  |  | 7 | 9 |  |
| changes of sign predicted but not observed, of 9 cells without one |  |  |  |  | 0 | 2 |  |

**TABLE S46. Observed and predicted learner gap Δ_M0 − Δ_M2, calibrated learners, 200 joint resamples.**

| Features | Concept | Observed gap [95% interval] | Predicted gap [95% interval] | Same sign in resamples |
| --- | --- | --- | --- | ---: |
| tabular | Color variegation | +1.83 [1.01, 2.53] | +1.43 [0.92, 1.97] | 1.000 |
| tabular | Size | +0.90 [0.33, 1.46] | +0.73 [0.23, 1.16] | 0.995 |
| tabular | Lesion-skin contrast | +1.84 [0.92, 2.72] | +1.55 [1.03, 2.08] | 1.000 |
| tabular | Asymmetry | −1.56 [−2.54, −0.75] | −0.96 [−1.70, −0.42] | 0.995 |
| tabular | Border irregularity | −1.64 [−2.66, −0.77] | −1.03 [−1.79, −0.41] | 1.000 |
| tabular | lesion-level slope, median R² | 0.89 [0.67, 1.09] | R² 0.53 | |
| image | Color variegation | +0.92 [0.57, 1.31] | +1.05 [0.73, 1.29] | 1.000 |
| image | Size | +0.72 [0.48, 0.97] | +0.72 [0.53, 0.89] | 1.000 |
| image | Lesion-skin contrast | +0.89 [0.43, 1.40] | +1.14 [0.76, 1.40] | 1.000 |
| image | Asymmetry | −0.71 [−1.19, −0.34] | −0.92 [−1.16, −0.63] | 1.000 |
| image | Border irregularity | −0.60 [−1.12, −0.18] | −0.85 [−1.09, −0.57] | 0.995 |
| image | lesion-level slope, median R² | 0.86 [0.66, 1.08] | R² 0.71 | |

**TABLE S47. Sign and magnitude of the gap from the predicted offset and from counts, 200 joint resamples.**

| Features | Concept | Observed gap, median | Ĝ_k, median | Count benchmark, median | Resamples with the observed sign: Ĝ_k / count benchmark | Mean absolute error: Ĝ_k / count benchmark |
| --- | --- | ---: | ---: | ---: | --- | --- |
| tabular | Color variegation | +1.83 | +1.43 | +1.57 | 200 / 200 of 200 | 0.45 / 0.36 |
| tabular | Size | +0.90 | +0.73 | +1.23 | 199 / 200 of 200 | 0.30 / 0.37 |
| tabular | Lesion-skin contrast | +1.84 | +1.55 | +1.53 | 200 / 200 of 200 | 0.43 / 0.42 |
| tabular | Asymmetry | −1.56 | −0.96 | −1.16 | 199 / 199 of 200 | 0.68 / 0.49 |
| tabular | Border irregularity | −1.64 | −1.03 | −1.15 | 200 / 200 of 200 | 0.68 / 0.57 |
| tabular | mean over the five concepts and the 200 resamples |  |  |  |  | 0.51 / 0.44; Ĝ_k closer in 76 of 200 |
| image | Color variegation | +0.92 | +1.05 | +1.57 | 200 / 200 of 200 | 0.18 / 0.65 |
| image | Size | +0.72 | +0.72 | +1.23 | 200 / 200 of 200 | 0.11 / 0.51 |
| image | Lesion-skin contrast | +0.89 | +1.14 | +1.53 | 200 / 200 of 200 | 0.27 / 0.64 |
| image | Asymmetry | −0.71 | −0.92 | −1.16 | 200 / 200 of 200 | 0.23 / 0.44 |
| image | Border irregularity | −0.60 | −0.85 | −1.15 | 199 / 199 of 200 | 0.25 / 0.51 |
| image | mean over the five concepts and the 200 resamples |  |  |  |  | 0.21 / 0.55; Ĝ_k closer in 194 of 200 |

**TABLE S48. Observed M0–M2 gap on the raw and on the calibrated logit, with the errors of the two predictions, 50 joint resamples.**

| Features | Concept | Raw gap | Calibrated gap | Ĝ_k | log *B*_V | Error on the raw logit: Ĝ_k / log *B*_V | Error on the calibrated logit: Ĝ_k / log *B*_V |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| tabular | Color variegation | +1.76 | +1.81 | +1.40 | +1.58 | 0.44 / 0.36 | 0.40 / 0.34 |
| tabular | Size | +0.94 | +0.90 | +0.69 | +1.27 | 0.30 / 0.36 | 0.27 / 0.40 |
| tabular | Lesion-skin contrast | +1.79 | +1.76 | +1.55 | +1.53 | 0.39 / 0.42 | 0.39 / 0.40 |
| tabular | Asymmetry | −1.56 | −1.58 | −1.03 | −1.16 | 0.66 / 0.48 | 0.67 / 0.49 |
| tabular | Border irregularity | −1.57 | −1.69 | −1.11 | −1.14 | 0.67 / 0.56 | 0.67 / 0.58 |
| tabular | all five concepts |  |  |  |  | 0.49 / 0.44 | 0.48 / 0.44 |
| image | Color variegation | +2.05 | +0.94 | +1.03 | +1.58 | 1.11 / 0.57 | 0.18 / 0.65 |
| image | Size | +1.78 | +0.74 | +0.72 | +1.27 | 1.03 / 0.52 | 0.11 / 0.51 |
| image | Lesion-skin contrast | +1.85 | +0.91 | +1.10 | +1.53 | 0.87 / 0.53 | 0.26 / 0.61 |
| image | Asymmetry | −1.36 | −0.74 | −0.89 | −1.16 | 0.65 / 0.46 | 0.22 / 0.41 |
| image | Border irregularity | −1.03 | −0.63 | −0.81 | −1.14 | 0.49 / 0.46 | 0.23 / 0.48 |
| image | all five concepts |  |  |  |  | 0.83 / 0.51 | 0.20 / 0.53 |

**TABLE S49. Difference between the tabular and the image pipeline, observed and predicted.**

| Design | Comparison | Concept | Observed difference [95%] | Difference of the offsets | Absolute error, offset / no difference | Replicates with the offset closer |
| --- | --- | --- | --- | ---: | --- | ---: |
| dose, raw | doses −1 to 0 | Color variegation | −0.74 [−1.01, −0.46] | −1.06 | **0.32** / 0.74 | 12 of 20 |
| dose, raw | doses 0 to 0.5 | Color variegation | −0.50 [−0.66, −0.36] | −0.53 | **0.02** / 0.50 | 14 of 20 |
| dose, raw | doses 0 to 1 | Color variegation | −1.11 [−1.34, −0.90] | −1.06 | **0.05** / 1.11 | 17 of 20 |
| dose, raw | doses −1 to 0 | Size | −0.95 [−1.20, −0.72] | −0.67 | **0.28** / 0.95 | 17 of 20 |
| dose, raw | doses 0 to 0.5 | Size | −0.09 [−0.27, 0.07] | −0.34 | 0.24 / **0.09** | 8 of 20 |
| dose, raw | doses 0 to 1 | Size | −0.52 [−0.71, −0.34] | −0.67 | **0.14** / 0.52 | 13 of 20 |
| dose, raw | doses −1 to 0 | Lesion-skin contrast | −0.70 [−0.97, −0.44] | −0.59 | **0.12** / 0.70 | 15 of 20 |
| dose, raw | doses 0 to 0.5 | Lesion-skin contrast | −0.12 [−0.32, 0.07] | −0.29 | 0.17 / **0.12** | 9 of 20 |
| dose, raw | doses 0 to 1 | Lesion-skin contrast | −0.98 [−1.27, −0.66] | −0.59 | **0.39** / 0.98 | 18 of 20 |
| dose, raw | mean over the nine cells |  |  |  | **0.19** / 0.64 |  |
| dose, calibrated | doses −1 to 0 | Color variegation | −0.08 [−0.30, 0.12] | −1.06 | 0.97 / **0.08** | 4 of 20 |
| dose, calibrated | doses 0 to 0.5 | Color variegation | −0.47 [−0.61, −0.35] | −0.53 | **0.06** / 0.47 | 14 of 20 |
| dose, calibrated | doses 0 to 1 | Color variegation | −0.96 [−1.12, −0.81] | −1.06 | **0.09** / 0.96 | 18 of 20 |
| dose, calibrated | doses −1 to 0 | Size | −0.39 [−0.59, −0.20] | −0.67 | **0.28** / 0.39 | 10 of 20 |
| dose, calibrated | doses 0 to 0.5 | Size | −0.16 [−0.36, 0.03] | −0.34 | 0.18 / **0.16** | 9 of 20 |
| dose, calibrated | doses 0 to 1 | Size | −0.11 [−0.34, 0.09] | −0.67 | 0.55 / **0.11** | 6 of 20 |
| dose, calibrated | doses −1 to 0 | Lesion-skin contrast | −0.25 [−0.42, −0.09] | −0.59 | 0.34 / **0.25** | 9 of 20 |
| dose, calibrated | doses 0 to 0.5 | Lesion-skin contrast | −0.24 [−0.40, −0.09] | −0.29 | **0.05** / 0.24 | 11 of 20 |
| dose, calibrated | doses 0 to 1 | Lesion-skin contrast | −0.86 [−1.10, −0.58] | −0.59 | **0.28** / 0.86 | 17 of 20 |
| dose, calibrated | mean over the nine cells |  |  |  | **0.31** / 0.39 |  |
| gap | M0 minus M2 | Color variegation | +0.88 [−0.04, 1.62] | +0.36 | **0.55** / 0.88 | 170 of 200 |
| gap | M0 minus M2 | Size | +0.20 [−0.52, 0.76] | −0.01 | 0.32 / **0.31** | 99 of 200 |
| gap | M0 minus M2 | Lesion-skin contrast | +0.91 [−0.10, 1.74] | +0.41 | **0.60** / 0.95 | 168 of 200 |
| gap | M0 minus M2 | Asymmetry | −0.79 [−1.94, 0.07] | −0.03 | **0.83** / 0.88 | 104 of 200 |
| gap | M0 minus M2 | Border irregularity | −0.96 [−2.15, −0.10] | −0.19 | **0.86** / 1.04 | 140 of 200 |
| gap | mean over the five concepts |  |  |  | **0.63** / 0.81 | 154 of 200 |
| source, *v* random | biopsied arm | Color variegation | −0.72 [−0.92, −0.52] | +0.02 | 0.74 / **0.72** | 1 of 20 |
| source, *v* random | biopsied arm | Size | −0.13 [−0.31, 0.04] | +0.46 | 0.59 / **0.13** | 5 of 20 |
| source, *v* random | biopsied arm | Lesion-skin contrast | −0.61 [−0.84, −0.39] | −0.09 | **0.52** / 0.61 | 19 of 20 |
| source, *v* random | tagged arm | Color variegation | −0.50 [−0.67, −0.33] | −1.63 | 1.12 / **0.50** | 3 of 20 |
| source, *v* random | tagged arm | Size | −0.07 [−0.24, 0.09] | −1.44 | 1.37 / **0.07** | 1 of 20 |
| source, *v* random | tagged arm | Lesion-skin contrast | −0.38 [−0.57, −0.19] | −1.46 | 1.08 / **0.38** | 4 of 20 |
| source, *v* random | mean over the six cells |  |  |  | 0.90 / **0.40** |  |
| source, *v* biopsied | biopsied arm | Color variegation | −0.15 [−0.25, −0.03] | +0.02 | 0.17 / **0.15** | 4 of 20 |
| source, *v* biopsied | biopsied arm | Size | +0.18 [0.10, 0.26] | +0.46 | 0.28 / **0.18** | 8 of 20 |
| source, *v* biopsied | biopsied arm | Lesion-skin contrast | −0.47 [−0.61, −0.33] | −0.09 | **0.38** / 0.47 | 17 of 20 |
| source, *v* biopsied | tagged arm | Color variegation | +0.19 [0.07, 0.30] | −1.63 | 1.81 / **0.19** | 0 of 20 |
| source, *v* biopsied | tagged arm | Size | +0.36 [0.28, 0.45] | −1.44 | 1.80 / **0.36** | 0 of 20 |
| source, *v* biopsied | tagged arm | Lesion-skin contrast | +0.10 [−0.06, 0.27] | −1.46 | 1.56 / **0.10** | 0 of 20 |
| source, *v* biopsied | mean over the six cells |  |  |  | 1.00 / **0.24** |  |

**TABLE S50. Calibrated M2 contrast predicted within the same replicate.**

| Features | Concept | Calibrated M0 contrast | Calibrated M2 contrast | Predicted M2 contrast, Δ̂_M0 − Ĝ_k | M2 sign matched: by Δ̂_M0 − Ĝ_k / by Δ̂_M0 − log *B*_V / by −Ĝ_k / by Δ̂_M0 | Reversal observed and predicted / observed only / neither / predicted only: offset | same four counts: count benchmark |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tabular | Color variegation | +0.79 [0.20, 1.40] | −0.99 [−1.33, −0.69] | −0.65 [−1.46, −0.07] | 49 / 49 / 50 / 0 | 49 / 1 / 0 / 0 | 49 / 1 / 0 / 0 |
| tabular | Size | +0.44 [−0.07, 0.97] | −0.43 [−0.72, −0.18] | −0.27 [−1.16, 0.25] | 39 / 50 / 50 / 3 | 36 / 11 / 3 / 0 | 47 / 0 / 3 / 0 |
| tabular | Lesion-skin contrast | +0.34 [−0.29, 0.91] | −1.48 [−1.96, −1.17] | −1.18 [−2.02, −0.58] | 50 / 50 / 50 / 10 | 40 / 0 / 10 / 0 | 40 / 0 / 10 / 0 |
| tabular | Asymmetry | −0.07 [−0.94, 0.60] | +1.42 [0.92, 1.83] | +0.72 [0.12, 1.71] | 49 / 48 / 50 / 19 | 30 / 1 / 19 / 0 | 29 / 2 / 19 / 0 |
| tabular | Border irregularity | +0.03 [−0.97, 0.70] | +1.58 [1.04, 2.00] | +0.91 [0.17, 1.90] | 49 / 49 / 50 / 26 | 23 / 1 / 26 / 0 | 23 / 1 / 26 / 0 |
| image | Color variegation | +0.52 [0.25, 0.84] | −0.40 [−0.58, −0.26] | −0.46 [−0.86, −0.10] | 49 / 50 / 50 / 0 | 49 / 1 / 0 / 0 | 50 / 0 / 0 / 0 |
| image | Size | +0.51 [0.31, 0.70] | −0.20 [−0.33, −0.10] | −0.18 [−0.43, 0.05] | 47 / 50 / 50 / 0 | 47 / 3 / 0 / 0 | 50 / 0 / 0 / 0 |
| image | Lesion-skin contrast | +0.26 [−0.10, 0.62] | −0.67 [−0.87, −0.45] | −0.76 [−1.30, −0.45] | 50 / 50 / 50 / 6 | 44 / 0 / 6 / 0 | 44 / 0 / 6 / 0 |
| image | Asymmetry | −0.05 [−0.39, 0.29] | +0.68 [0.51, 0.88] | +0.77 [0.48, 1.24] | 50 / 50 / 50 / 16 | 34 / 0 / 16 / 0 | 34 / 0 / 16 / 0 |
| image | Border irregularity | +0.09 [−0.24, 0.43] | +0.72 [0.55, 0.95] | +0.86 [0.58, 1.36] | 50 / 50 / 50 / 31 | 19 / 0 / 31 / 0 | 19 / 0 / 31 / 0 |

**TABLE S51. Split-sample errors-in-variables diagnostic for the lesion-level slope.**

| Features | Least-squares slope on log ĝ_A [95% interval] | Instrumented slope [95% interval] | Reliability of log ĝ [95% interval] |
| --- | --- | --- | --- |
| tabular | 0.98 [0.72, 1.20] | 1.33 [1.01, 1.69] | 0.74 [0.61, 0.83] |
| image | 0.98 [0.72, 1.28] | 1.32 [0.92, 1.75] | 0.76 [0.57, 0.85] |

**TABLE S52. Lesion-level slope of the learner gap for two model classes of ĝ.**

| Features | Model for ĝ | Test population | Slope [95% interval] | Median R² | Concepts with sign agreement ≥ 97.5% | Concept calibration slope [95% interval] |
| --- | --- | --- | --- | ---: | ---: | --- |
| tabular | perceptron | all lesions | 0.87 [0.66, 1.13] | 0.50 | 5 of 5 | 1.43 [0.89, 2.26] |
| tabular | perceptron | σ̂ at or above the 1st-percentile cutoff | 0.85 [0.66, 1.12] | 0.46 | 4 of 5 | 1.46 [0.69, 2.68] |
| tabular | gradient boosting | all lesions | 1.29 [0.91, 2.20] | 0.30 | 5 of 5 | 1.97 [1.14, 4.41] |
| tabular | gradient boosting | σ̂ at or above the 1st-percentile cutoff | 1.17 [0.86, 2.09] | 0.23 | 5 of 5 | 1.90 [0.77, 4.24] |
| image | perceptron | all lesions | 0.86 [0.66, 1.03] | 0.69 | 5 of 5 | 0.82 [0.50, 1.29] |
| image | perceptron | σ̂ at or above the 1st-percentile cutoff | 0.83 [0.64, 1.01] | 0.65 | 5 of 5 | 0.70 [0.30, 1.34] |
| image | gradient boosting | all lesions | 0.85 [0.62, 2.52] | 0.23 | 5 of 5 | 1.81 [0.86, 8.36] |
| image | gradient boosting | σ̂ at or above the 1st-percentile cutoff | 0.76 [0.54, 1.98] | 0.20 | 5 of 5 | 1.50 [0.53, 6.45] |

**TABLE S53. Within-patient and between-patient dependence of verification on appearance among recorded negatives.**

| Concept | Within patient (SE) | Between patients (SE) |
| --- | --- | --- |
| Color variegation | +0.933 (0.037) | +0.101 (0.146) |
| Size | +0.312 (0.014) | −0.358 (0.229) |
| Lesion-skin contrast | +0.958 (0.033) | −0.102 (0.107) |
| Asymmetry | −0.518 (0.073) | −0.699 (0.152) |
| Border irregularity | −0.329 (0.072) | −0.700 (0.148) |

**TABLE S54. Factorization of the verification ratio among recorded negatives.**

| Concept | Tagged share of recorded negatives, lower / upper tertile | Tag ratio [95% interval] | Linked share of tagged recorded negatives, lower / upper tertile | Link ratio [95% interval] | *B*_V, their product |
| --- | --- | --- | --- | --- | ---: |
| Color variegation | 3.01 / 9.87 percent | 3.28 [2.89, 3.73] | 2.49 / 3.77 percent | 1.51 [1.21, 1.94] | 4.96 |
| Size | 4.43 / 9.04 percent | 2.04 [1.80, 2.35] | 2.18 / 3.84 percent | 1.77 [1.40, 2.28] | 3.60 |
| Lesion-skin contrast | 1.89 / 11.01 percent | 5.83 [5.12, 6.58] | 3.97 / 3.35 percent | 0.85 [0.67, 1.08] | 4.93 |
| Asymmetry | 9.19 / 2.51 percent | 0.27 [0.24, 0.31] | 3.18 / 3.70 percent | 1.16 [0.91, 1.45] | 0.32 |
| Border irregularity | 9.32 / 2.23 percent | 0.24 [0.21, 0.27] | 2.94 / 3.97 percent | 1.35 [1.06, 1.67] | 0.32 |

**TABLE S55. Log odds ratio of the recorded label between the outer tertiles, by layer of the release.**

| Concept | Recorded positives, lower / upper tertile | Recorded negatives, lower / upper tertile: all lesions | tagged, *F* = 1 | linked, *S* = 1 | Log OR of *Y*, all lesions [95% interval] | tagged, *F* = 1 | linked, *S* = 1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Color variegation | 118 / 232 | 133,569 / 133,455 | 4,018 / 13,166 | 100 / 496 | +0.68 [0.39, 0.95] | −0.51 [−0.79, −0.21] | −0.93 [−1.26, −0.57] |
| Size | 122 / 241 | 133,751 / 133,486 | 5,923 / 12,068 | 129 / 464 | +0.68 [0.43, 0.95] | −0.03 [−0.31, 0.28] | −0.60 [−0.92, −0.27] |
| Lesion-skin contrast | 128 / 172 | 133,559 / 133,515 | 2,520 / 14,695 | 100 / 493 | +0.30 [0.01, 0.60] | −1.47 [−1.75, −1.16] | −1.30 [−1.63, −0.95] |
| Asymmetry | 121 / 151 | 133,650 / 133,540 | 12,280 / 3,353 | 390 / 124 | +0.22 [−0.08, 0.51] | +1.52 [1.24, 1.79] | +1.37 [1.03, 1.70] |
| Border irregularity | 97 / 158 | 133,589 / 133,529 | 12,448 / 2,975 | 366 / 118 | +0.49 [0.21, 0.78] | +1.92 [1.62, 2.21] | +1.62 [1.28, 1.97] |

**TABLE S56. Verification ratios and marginal analysis among lesions of at least 2.5 mm.**

| Concept | Lower-tertile linked lesions below 2.5 mm, recorded positives / negatives | Tag ratio [95%] | Link ratio [95%] | *B*_V [95%] | RR_Y [95%] | Verified-only log odds ratio [95%] | Joint threshold |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| Color variegation | 95 of 118 / 78 of 100 | 11.68 [10.12, 13.52] | 1.86 [1.25, 2.98] | 21.70 [14.63, 35.49] | 9.85 [6.27, 16.95] | −0.79 [−1.47, −0.11] | 0.20 |
| Size | 101 of 122 / 103 of 129 | 7.71 [6.61, 9.06] | 2.24 [1.56, 3.61] | 17.29 [12.40, 27.99] | 11.10 [7.20, 20.20] | −0.44 [−1.10, 0.24] | none |
| Lesion-skin contrast | 78 of 128 / 60 of 100 | 11.98 [10.53, 13.60] | 0.96 [0.72, 1.35] | 11.51 [8.55, 16.53] | 3.27 [2.24, 4.84] | −1.26 [−1.73, −0.80] | 0.45 |
| Asymmetry | 9 of 121 / 16 of 390 | 0.19 [0.17, 0.21] | 1.02 [0.77, 1.34] | 0.19 [0.14, 0.25] | 0.82 [0.59, 1.14] | 1.45 [1.07, 1.85] | none |
| Border irregularity | 23 of 97 / 38 of 366 | 0.25 [0.22, 0.29] | 1.21 [0.94, 1.53] | 0.30 [0.24, 0.38] | 1.77 [1.28, 2.48] | 1.76 [1.40, 2.16] | none |

**TABLE S57. Learned contrasts among lesions of at least 2.5 mm.**

| Features | Concept | Original learners, Δ_M0 / Δ_M2: all test lesions; restricted | Refitted Δ_M0 [95%] | Refitted Δ_M2 [95%] | Opposite signs | Separated at 95% / at 0.42 and 99.58% | Calibrated gap / Ĝ_k / count benchmark, medians | Point tipping floor / stability threshold |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| tabular | Color variegation | +1.02 / −0.95; +1.10 / −0.97 | +2.54 [1.63, 3.79] | −0.75 [−1.39, −0.29] | 994 of 1,000 | yes / no, unresolved | +2.96 / +2.61 / +2.91 | 0.10 / 0.25 |
| tabular | Size | +0.65 / −0.46; +0.73 / −0.51 | +2.39 [1.68, 3.33] | −0.31 [−0.75, 0.08] | 948 of 1,000 | no / no | +2.29 / +2.21 / +2.69 | 0.11 / 0.26 |
| tabular | Lesion-skin contrast | +0.52 / −1.50; +0.59 / −1.48 | +1.68 [0.62, 2.94] | −1.36 [−2.06, −0.83] | 999 of 1,000 | yes / yes | +2.83 / +2.19 / +2.25 | 0.21 / 0.53 |
| tabular | Asymmetry | −0.29 / +1.36; −0.33 / +1.35 | −0.72 [−1.80, 0.33] | +1.32 [0.80, 1.95] | 906 of 1,000 | no / no; outside the family | −1.86 / −1.11 / −1.72 | outside the analysis |
| tabular | Border irregularity | −0.19 / +1.51; −0.19 / +1.50 | −0.20 [−1.29, 0.90] | +1.47 [0.88, 2.14] | 595 of 1,000 | no / no; outside the family | −1.61 / −0.85 / −1.22 | outside the analysis |
| image | Color variegation | +1.64 / −0.66; +1.68 / −0.66 | +2.61 [1.70, 2.81] | −0.61 [−1.02, −0.34] | 1,000 of 1,000 | yes / yes | +1.02 / +1.22 / +2.91 | 0.41 / 0.58 |
| image | Size | +1.56 / −0.32; +1.60 / −0.35 | +2.05 [1.51, 2.30] | −0.42 [−0.70, −0.19] | 1,000 of 1,000 | yes / yes | +0.81 / +0.90 / +2.69 | 0.50 / 0.63 |
| image | Lesion-skin contrast | +1.01 / −1.07; +1.05 / −1.07 | +2.22 [1.22, 2.57] | −0.91 [−1.49, −0.57] | 1,000 of 1,000 | yes / yes | +1.06 / +1.36 / +2.25 | 0.47 / 0.67 |
| image | Asymmetry | −0.50 / +1.09; −0.53 / +1.09 | −1.32 [−1.71, −0.50] | +0.94 [0.61, 1.55] | 999 of 1,000 | yes / yes; outside the family | −0.82 / −1.09 / −1.72 | outside the analysis |
| image | Border irregularity | −0.09 / +1.18; −0.11 / +1.17 | −0.95 [−1.40, −0.08] | +0.98 [0.65, 1.63] | 987 of 1,000 | yes / no; outside the family | −0.72 / −1.01 / −1.22 | outside the analysis |

**TABLE S58. Training lesions of M2 in the outer tertiles, full release and lesions of at least 2.5 mm.**

| Training lesions of M2 | Concept | Lower tertile, recorded negatives | Lower tertile, recorded positives | Upper tertile, recorded negatives | Upper tertile, recorded positives |
| --- | --- | ---: | ---: | ---: | ---: |
| full release | Color variegation | 57 (53) | 61 (52) | 294 (223) | 138 (108) |
| full release | Size | 77 (69) | 65 (53) | 269 (210) | 144 (112) |
| full release | Lesion-skin contrast | 58 (53) | 70 (57) | 295 (219) | 107 (90) |
| at least 2.5 mm | Color variegation | 14 (14) | 11 (11) | 285 (216) | 137 (107) |
| at least 2.5 mm | Size | 17 (17) | 9 (9) | 269 (210) | 144 (112) |
| at least 2.5 mm | Lesion-skin contrast | 26 (26) | 28 (25) | 271 (204) | 101 (85) |

**TABLE S59. Adjusted log odds ratio of verification among recorded negatives by acquisition site, with standard errors.**

| Site | Biopsied recorded negatives in the outer tertiles of color variegation | Color variegation | Size | Lesion-skin contrast |
| --- | ---: | --- | --- | --- |
| Site 1 | 28 | +3.317 (1.026) | +1.445 (0.492) | +3.077 (1.052) |
| Site 2 | 82 | +2.862 (0.458) | +2.457 (0.458) | +2.971 (0.590) |
| Site 3 | 15 | separated | separated | separated |
| Site 4 | 114 | +1.496 (0.231) | +1.228 (0.208) | +1.501 (0.233) |
| Site 5 | 230 | +1.206 (0.167) | +1.187 (0.166) | +1.214 (0.171) |
| Site 6 | 120 | +1.308 (0.275) | +0.972 (0.217) | +1.791 (0.361) |
| Site 7 | 7 in all tertiles | fewer than ten biopsied recorded negatives | fewer than ten biopsied recorded negatives | fewer than ten biopsied recorded negatives |

**TABLE S60. Heterogeneity of the adjusted log odds ratio of verification across acquisition sites.**

| Concept | Estimable sites | Q (df) | I² | Between-site variance τ²_site | Pooled adjusted log OR [95% interval] | Site range |
| --- | ---: | --- | ---: | ---: | --- | --- |
| Color variegation | 5 | 15.2 (4) | 0.74 | 0.232 | 1.70 [1.17, 2.23] | [1.21, 3.32] |
| Size | 5 | 8.8 (4) | 0.55 | 0.076 | 1.30 [0.96, 1.65] | [0.97, 2.46] |
| Lesion-skin contrast | 5 | 11.9 (4) | 0.66 | 0.199 | 1.75 [1.23, 2.28] | [1.21, 3.08] |

**TABLE S61. Learned contrasts with one acquisition site left out, mean over seeds 0 to 2.**

| Features | Site left out | Color Δ_M0 / Δ_M2 | Size Δ_M0 / Δ_M2 | Contrast Δ_M0 / Δ_M2 |
| --- | --- | --- | --- | --- |
| tabular | Site 1 | +0.85 / −1.05 | +0.52 / −0.49 | +0.18 / −1.70 |
| tabular | Site 2 | +0.59 / −1.06 | +0.39 / −0.46 | +0.09 / −1.69 |
| tabular | Site 3 | +1.02 / −1.01 | +0.58 / −0.48 | +0.50 / −1.55 |
| tabular | Site 4 | +1.19 / −0.96 | +0.75 / −0.32 | +0.72 / −1.59 |
| tabular | Site 5 | +0.79 / −0.83 | +0.41 / −0.37 | +0.74 / −1.22 |
| tabular | Site 6 | +1.03 / −1.08 | +0.58 / −0.58 | +0.58 / −1.56 |
| tabular | Site 7 | +0.81 / −0.95 | +0.48 / −0.42 | +0.35 / −1.51 |
| image | Site 1 | +1.15 / −0.68 | +1.18 / −0.36 | +0.38 / −1.08 |
| image | Site 2 | +0.70 / −0.80 | +0.98 / −0.41 | −0.08 / −1.26 |
| image | Site 3 | +0.92 / −0.69 | +1.00 / −0.34 | +0.21 / −1.09 |
| image | Site 4 | +1.50 / −0.62 | +1.42 / −0.37 | +0.75 / −0.92 |
| image | Site 5 | +2.19 / −0.59 | +1.74 / −0.28 | +1.84 / −0.90 |
| image | Site 6 | +0.62 / −0.56 | +0.81 / −0.29 | −0.08 / −0.93 |
| image | Site 7 | +1.31 / −0.75 | +1.32 / −0.39 | +0.59 / −1.17 |

**TABLE S62. Color variegation contrasts by capture lighting, original fits.**

| Test population | Lesions, lower / upper | Patients, lower / upper | Malignant, lower / upper | M0 tabular | M2 tabular | M0 image | M2 image | Opposite signs, tabular / image |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| all test | 27,316 / 25,451 | 208 / 208 | 25 / 47 | +1.02 [0.75, 1.27] | −0.95 [−1.07, −0.82] | +1.64 [1.40, 1.87] | −0.66 [−0.76, −0.56] | 100.0 / 100.0 percent |
| cross-polarized | 21,903 / 18,913 | 135 / 135 | 11 / 31 | +1.16 [0.88, 1.46] | −0.91 [−1.05, −0.77] | +1.82 [1.58, 2.04] | −0.61 [−0.71, −0.50] | 100.0 / 100.0 percent |
| white light | 5,413 / 6,538 | 79 / 79 | 14 / 16 | +0.42 [0.11, 0.77] | −1.03 [−1.29, −0.79] | +0.72 [0.14, 1.19] | −0.76 [−1.03, −0.54] | 99.5 / 99.1 percent |
| Site 5, cross-polarized | 1,746 / 1,311 | 5 / 5 | 0 / 0 | +0.34 [−0.24, 1.21] | −1.61 [−1.83, −0.68] | +2.90 [1.11, 3.60] | −0.72 [−0.95, −0.27] | 86.7 / 100.0 percent |
| Site 5, white light | 5,405 / 6,517 | 73 / 73 | 12 / 13 | +0.41 [0.09, 0.75] | −1.03 [−1.29, −0.80] | +0.72 [0.21, 1.17] | −0.76 [−1.03, −0.54] | 99.4 / 99.6 percent |

**TABLE S63. Learned contrasts in a verification-propensity-restricted test population, joint intervals.**

| Features | Concept | Threshold percentile | Δ_M0 [95% interval] | Δ_M2 [95% interval] | Signs separated at 95% |
| --- | --- | ---: | --- | --- | --- |
| tabular | Color variegation | 1 | +0.35 [−0.64, 1.07] | −1.04 [−1.48, −0.68] | no |
| tabular | Color variegation | 5 | −0.05 [−1.13, 0.71] | −1.27 [−1.73, −0.82] | no |
| tabular | Color variegation | 10 | −0.13 [−1.22, 0.67] | −1.31 [−1.79, −0.81] | no |
| tabular | Size | 1 | +0.35 [−0.43, 0.88] | −0.47 [−0.73, −0.14] | no |
| tabular | Size | 5 | +0.34 [−0.52, 0.88] | −0.55 [−0.88, −0.15] | no |
| tabular | Size | 10 | +0.29 [−0.60, 0.91] | −0.58 [−0.96, −0.13] | no |
| tabular | Lesion-skin contrast | 1 | −0.11 [−1.27, 0.72] | −1.61 [−2.14, −1.15] | no |
| tabular | Lesion-skin contrast | 5 | −0.57 [−1.84, 0.33] | −1.84 [−2.40, −1.31] | no |
| tabular | Lesion-skin contrast | 10 | −0.61 [−1.90, 0.32] | −1.88 [−2.45, −1.33] | no |
| image | Color variegation | 1 | +0.78 [−0.43, 1.52] | −0.70 [−1.27, −0.45] | no |
| image | Color variegation | 5 | +0.13 [−1.08, 1.02] | −0.81 [−1.46, −0.52] | no |
| image | Color variegation | 10 | +0.34 [−0.91, 1.25] | −0.84 [−1.55, −0.53] | no |
| image | Size | 1 | +1.14 [0.28, 1.69] | −0.31 [−0.70, −0.13] | yes |
| image | Size | 5 | +1.09 [0.21, 1.69] | −0.29 [−0.73, −0.06] | yes |
| image | Size | 10 | +1.34 [0.35, 2.00] | −0.31 [−0.82, −0.04] | yes |
| image | Lesion-skin contrast | 1 | +0.08 [−1.33, 0.99] | −1.14 [−1.89, −0.82] | no |
| image | Lesion-skin contrast | 5 | −0.77 [−2.12, 0.22] | −1.27 [−2.10, −0.90] | no |
| image | Lesion-skin contrast | 10 | −0.66 [−2.02, 0.33] | −1.31 [−2.19, −0.92] | no |

**TABLE S64. Learned contrasts on all test lesions, on those above the verification-propensity cutoff and on manually tagged ones.**

| Features | Population (share of test) | Concept | Δ_M0 [95% interval] | Δ_M2 [95% interval] | Share of resamples with opposite signs |
| --- | --- | --- | --- | --- | ---: |
| tabular | all test lesions (100 percent) | Color variegation | +1.02 [0.77, 1.28] | −0.95 [−1.08, −0.83] | 1.000 |
| tabular | all test lesions (100 percent) | Size | +0.65 [0.47, 0.87] | −0.46 [−0.56, −0.37] | 1.000 |
| tabular | all test lesions (100 percent) | Lesion-skin contrast | +0.52 [0.19, 0.85] | −1.50 [−1.65, −1.34] | 1.000 |
| tabular | σ̂ at or above the 1st-percentile cutoff (68 percent) | Color variegation | +0.35 [0.06, 0.66] | −1.04 [−1.18, −0.90] | 0.991 |
| tabular | σ̂ at or above the 1st-percentile cutoff (68 percent) | Size | +0.35 [0.16, 0.56] | −0.47 [−0.59, −0.34] | 1.000 |
| tabular | σ̂ at or above the 1st-percentile cutoff (68 percent) | Lesion-skin contrast | −0.11 [−0.48, 0.28] | −1.61 [−1.78, −1.44] | 0.273 |
| tabular | manually tagged lesions (6 percent) | Color variegation | −0.22 [−0.55, 0.12] | −0.97 [−1.15, −0.74] | 0.105 |
| tabular | manually tagged lesions (6 percent) | Size | +0.59 [0.24, 0.93] | −0.36 [−0.61, −0.09] | 0.998 |
| tabular | manually tagged lesions (6 percent) | Lesion-skin contrast | −1.64 [−2.06, −1.26] | −1.75 [−1.92, −1.56] | 0.000 |
| image | all test lesions (100 percent) | Color variegation | +1.64 [1.38, 1.86] | −0.66 [−0.76, −0.56] | 1.000 |
| image | all test lesions (100 percent) | Size | +1.56 [1.31, 1.87] | −0.32 [−0.40, −0.26] | 1.000 |
| image | all test lesions (100 percent) | Lesion-skin contrast | +1.01 [0.63, 1.36] | −1.07 [−1.21, −0.96] | 1.000 |
| image | σ̂ at or above the 1st-percentile cutoff (68 percent) | Color variegation | +0.78 [0.45, 1.09] | −0.70 [−0.81, −0.59] | 1.000 |
| image | σ̂ at or above the 1st-percentile cutoff (68 percent) | Size | +1.14 [0.87, 1.43] | −0.31 [−0.39, −0.23] | 1.000 |
| image | σ̂ at or above the 1st-percentile cutoff (68 percent) | Lesion-skin contrast | +0.08 [−0.31, 0.46] | −1.14 [−1.28, −1.01] | 0.665 |
| image | manually tagged lesions (6 percent) | Color variegation | +1.32 [0.92, 1.69] | −0.77 [−0.94, −0.57] | 1.000 |
| image | manually tagged lesions (6 percent) | Size | +1.95 [1.58, 2.33] | −0.39 [−0.61, −0.15] | 1.000 |
| image | manually tagged lesions (6 percent) | Lesion-skin contrast | +0.03 [−0.55, 0.56] | −1.23 [−1.41, −1.04] | 0.503 |

**TABLE S65. Verification-propensity-restricted analysis under three estimates of σ, test-patient bootstrap conditional on the fitted learners.**

| Features | Estimate of σ | Threshold | Test retained | Changed membership | Color Δ_M0 [95% interval] | Color Δ_M2 [95% interval] | Signs separated at 95%: color / size / contrast |
| --- | --- | ---: | ---: | ---: | --- | --- | --- |
| tabular | gradient boosting, tabular (common) | 1st | 0.68 | 0.00 | +0.35 [0.05, 0.67] | −1.04 [−1.18, −0.91] | yes / yes / no |
| tabular | gradient boosting, tabular (common) | 5th | 0.36 | 0.00 | −0.05 [−0.41, 0.35] | −1.27 [−1.44, −1.08] | no / yes / no |
| tabular | gradient boosting, tabular (common) | 10th | 0.23 | 0.00 | −0.13 [−0.52, 0.32] | −1.31 [−1.51, −1.08] | no / no / no |
| tabular | perceptron, tabular | 1st | 0.62 | 0.23 | +0.23 [0.06, 0.42] | −1.07 [−1.20, −0.94] | yes / yes / no |
| tabular | perceptron, tabular | 5th | 0.28 | 0.19 | −0.40 [−0.60, −0.18] | −1.30 [−1.46, −1.13] | no / yes / no |
| tabular | perceptron, tabular | 10th | 0.19 | 0.13 | −0.68 [−0.92, −0.44] | −1.38 [−1.57, −1.19] | no / no / no |
| tabular | perceptron, image | 1st | 0.73 | 0.28 | +0.85 [0.60, 1.12] | −1.02 [−1.15, −0.90] | yes / yes / no |
| tabular | perceptron, image | 5th | 0.42 | 0.31 | +0.88 [0.59, 1.18] | −1.13 [−1.27, −0.99] | yes / yes / no |
| tabular | perceptron, image | 10th | 0.22 | 0.23 | +1.10 [0.73, 1.48] | −1.21 [−1.37, −1.04] | yes / yes / yes |
| image | gradient boosting, tabular (common) | 1st | 0.68 | 0.00 | +0.78 [0.45, 1.07] | −0.70 [−0.80, −0.59] | yes / yes / no |
| image | gradient boosting, tabular (common) | 5th | 0.36 | 0.00 | +0.13 [−0.36, 0.52] | −0.81 [−0.94, −0.67] | no / yes / no |
| image | gradient boosting, tabular (common) | 10th | 0.23 | 0.00 | +0.34 [−0.20, 0.78] | −0.84 [−1.00, −0.68] | no / yes / no |
| image | perceptron, tabular | 1st | 0.62 | 0.23 | +1.23 [0.97, 1.49] | −0.74 [−0.85, −0.64] | yes / yes / yes |
| image | perceptron, tabular | 5th | 0.28 | 0.19 | +0.84 [0.52, 1.15] | −0.90 [−1.04, −0.76] | yes / yes / no |
| image | perceptron, tabular | 10th | 0.19 | 0.13 | +0.70 [0.32, 1.07] | −0.95 [−1.12, −0.78] | yes / yes / no |
| image | perceptron, image | 1st | 0.73 | 0.28 | +0.68 [0.46, 0.85] | −0.69 [−0.80, −0.59] | yes / yes / no |
| image | perceptron, image | 5th | 0.42 | 0.31 | −0.29 [−0.54, −0.06] | −0.76 [−0.88, −0.64] | no / yes / no |
| image | perceptron, image | 10th | 0.22 | 0.23 | −0.82 [−1.10, −0.56] | −0.83 [−0.98, −0.69] | no / yes / no |

**TABLE S66. Contrasts of color variegation among the retained test lesions, unweighted and reweighted.**

| Features | Estimate of σ | Threshold | Share of test | M0: unweighted / reweighted [95% interval] | M2: unweighted / reweighted [95% interval] |
| --- | --- | ---: | ---: | --- | --- |
| tabular | full population | none | 1.00 | +1.02 [0.75, 1.27] | −0.95 [−1.07, −0.84] |
| tabular | perceptron, tabular | 1st | 0.62 | +0.23 / +0.23 [0.04, 0.40] | −1.07 / −1.02 [−1.15, −0.91] |
| tabular | perceptron, tabular | 5th | 0.28 | −0.40 / −0.40 [−0.60, −0.20] | −1.30 / −1.18 [−1.33, −1.05] |
| tabular | perceptron, tabular | 10th | 0.19 | −0.68 / −0.44 [−0.79, −0.10] | −1.38 / −1.25 [−1.45, −1.07] |
| tabular | perceptron, image | 1st | 0.73 | +0.85 / +0.78 [0.53, 1.03] | −1.02 / −0.98 [−1.10, −0.87] |
| tabular | perceptron, image | 5th | 0.42 | +0.88 / +0.63 [0.36, 0.87] | −1.13 / −1.04 [−1.16, −0.92] |
| tabular | perceptron, image | 10th | 0.22 | +1.10 / +0.58 [0.29, 0.85] | −1.21 / −1.05 [−1.19, −0.90] |
| tabular | gradient boosting, tabular | 1st | 0.68 | +0.35 / +0.26 [−0.01, 0.54] | −1.04 / −1.02 [−1.15, −0.90] |
| tabular | gradient boosting, tabular | 5th | 0.36 | −0.05 / −0.12 [−0.39, 0.16] | −1.27 / −1.10 [−1.23, −0.95] |
| tabular | gradient boosting, tabular | 10th | 0.23 | −0.13 / +0.22 [−0.17, 0.78] | −1.31 / −1.11 [−1.27, −0.90] |
| image | full population | none | 1.00 | +1.64 [1.41, 1.87] | −0.66 [−0.76, −0.55] |
| image | perceptron, tabular | 1st | 0.62 | +1.23 / +1.00 [0.78, 1.22] | −0.74 / −0.68 [−0.79, −0.57] |
| image | perceptron, tabular | 5th | 0.28 | +0.84 / +0.13 [−0.16, 0.38] | −0.90 / −0.76 [−0.89, −0.62] |
| image | perceptron, tabular | 10th | 0.19 | +0.70 / −0.44 [−0.96, −0.00] | −0.95 / −0.81 [−1.01, −0.62] |
| image | perceptron, image | 1st | 0.73 | +0.68 / +0.66 [0.45, 0.85] | −0.69 / −0.65 [−0.75, −0.55] |
| image | perceptron, image | 5th | 0.42 | −0.29 / −0.31 [−0.53, −0.10] | −0.76 / −0.68 [−0.79, −0.58] |
| image | perceptron, image | 10th | 0.22 | −0.82 / −0.82 [−1.07, −0.56] | −0.83 / −0.70 [−0.83, −0.60] |
| image | gradient boosting, tabular | 1st | 0.68 | +0.78 / +0.74 [0.42, 1.05] | −0.70 / −0.67 [−0.78, −0.56] |
| image | gradient boosting, tabular | 5th | 0.36 | +0.13 / −0.09 [−0.47, 0.34] | −0.81 / −0.66 [−0.78, −0.55] |
| image | gradient boosting, tabular | 10th | 0.23 | +0.34 / −0.30 [−0.68, 0.27] | −0.84 / −0.66 [−0.84, −0.51] |

**TABLE S67. Marginal tertile contrasts and a weighting sensitivity analysis toward balance on the other concepts.**

| Features | Concept | Δ_M0: marginal / weighted toward the other concepts [95% interval] | Δ_M2: marginal / weighted toward the other concepts [95% interval] |
| --- | --- | --- | --- |
| tabular | Color variegation | +1.02 / +1.09 [0.75, 1.38] | −0.95 / −0.42 [−0.63, −0.19] |
| tabular | Size | +0.65 / −0.06 [−0.37, 0.21] | −0.46 / −0.07 [−0.33, 0.17] |
| tabular | Lesion-skin contrast | +0.52 / −1.12 [−1.61, −0.68] | −1.50 / −0.59 [−0.79, −0.40] |
| image | Color variegation | +1.64 / +0.73 [−0.29, 1.71] | −0.66 / −0.07 [−0.25, 0.11] |
| image | Size | +1.56 / +0.09 [−0.55, 0.77] | −0.32 / +0.30 [0.12, 0.51] |
| image | Lesion-skin contrast | +1.01 / +0.35 [−0.36, 0.89] | −1.07 / −0.06 [−0.25, 0.13] |

**TABLE S68. Balance of the reweighted contrasts among retained lesions and of the balanced contrasts.**

| Concept | Estimate of σ | Threshold | Tertile | Supported / all lesions | Largest standardized difference, unweighted / weighted | Effective sample size |
| --- | --- | ---: | --- | --- | --- | ---: |
| Color variegation | common, gradient boosting on tabular features | 1st percentile | lower | 13,066 / 27,316 | 0.08 / 0.01 | 12,914 |
| Color variegation | common, gradient boosting on tabular features | 1st percentile | upper | 23,577 / 25,451 | 0.07 / 0.00 | 23,092 |
| Color variegation | common, gradient boosting on tabular features | 5th percentile | lower | 4,508 / 27,316 | 0.18 / 0.11 | 4,078 |
| Color variegation | common, gradient boosting on tabular features | 5th percentile | upper | 17,042 / 25,451 | 0.28 / 0.04 | 12,068 |
| Color variegation | common, gradient boosting on tabular features | 10th percentile | lower | 2,413 / 27,316 | 0.35 / 0.70 | 1,325 |
| Color variegation | common, gradient boosting on tabular features | 10th percentile | upper | 12,163 / 25,451 | 0.46 / 0.09 | 6,371 |
| Color variegation | perceptron on tabular features | 1st percentile | lower | 14,164 / 27,316 | 0.19 / 0.07 | 11,712 |
| Color variegation | perceptron on tabular features | 1st percentile | upper | 20,455 / 25,451 | 0.13 / 0.01 | 19,434 |
| Color variegation | perceptron on tabular features | 5th percentile | lower | 4,792 / 27,316 | 0.39 / 0.35 | 1,624 |
| Color variegation | perceptron on tabular features | 5th percentile | upper | 12,721 / 25,451 | 0.35 / 0.04 | 8,939 |
| Color variegation | perceptron on tabular features | 10th percentile | lower | 2,659 / 27,316 | 0.51 / 0.90 | 288 |
| Color variegation | perceptron on tabular features | 10th percentile | upper | 9,546 / 25,451 | 0.50 / 0.07 | 5,490 |
| Color variegation | perceptron on image features | 1st percentile | lower | 17,333 / 27,316 | 0.03 / 0.00 | 17,302 |
| Color variegation | perceptron on image features | 1st percentile | upper | 21,479 / 25,451 | 0.07 / 0.00 | 21,319 |
| Color variegation | perceptron on image features | 5th percentile | lower | 7,993 / 27,316 | 0.07 / 0.01 | 7,951 |
| Color variegation | perceptron on image features | 5th percentile | upper | 14,897 / 25,451 | 0.19 / 0.01 | 14,013 |
| Color variegation | perceptron on image features | 10th percentile | lower | 3,616 / 27,316 | 0.07 / 0.01 | 3,587 |
| Color variegation | perceptron on image features | 10th percentile | upper | 8,766 / 25,451 | 0.34 / 0.03 | 7,199 |
| Size | common, gradient boosting on tabular features | 1st percentile | lower | 14,351 / 26,841 | 0.22 / 0.02 | 13,426 |
| Size | common, gradient boosting on tabular features | 1st percentile | upper | 22,459 / 26,150 | 0.14 / 0.01 | 20,958 |
| Size | common, gradient boosting on tabular features | 5th percentile | lower | 5,529 / 26,841 | 0.45 / 0.14 | 3,643 |
| Size | common, gradient boosting on tabular features | 5th percentile | upper | 15,510 / 26,150 | 0.40 / 0.07 | 9,147 |
| Size | common, gradient boosting on tabular features | 10th percentile | lower | 2,937 / 26,841 | 0.58 / 0.43 | 1,147 |
| Size | common, gradient boosting on tabular features | 10th percentile | upper | 11,378 / 26,150 | 0.59 / 0.12 | 4,943 |
| Size | perceptron on tabular features | 1st percentile | lower | 15,949 / 26,841 | 0.08 / 0.02 | 14,767 |
| Size | perceptron on tabular features | 1st percentile | upper | 18,286 / 26,150 | 0.27 / 0.02 | 15,339 |
| Size | perceptron on tabular features | 5th percentile | lower | 5,919 / 26,841 | 0.24 / 0.10 | 4,112 |
| Size | perceptron on tabular features | 5th percentile | upper | 10,817 / 26,150 | 0.61 / 0.08 | 5,343 |
| Size | perceptron on tabular features | 10th percentile | lower | 3,368 / 26,841 | 0.41 / 0.23 | 1,638 |
| Size | perceptron on tabular features | 10th percentile | upper | 8,196 / 26,150 | 0.76 / 0.12 | 3,259 |
| Size | perceptron on image features | 1st percentile | lower | 18,111 / 26,841 | 0.07 / 0.00 | 17,959 |
| Size | perceptron on image features | 1st percentile | upper | 21,041 / 26,150 | 0.10 / 0.00 | 20,657 |
| Size | perceptron on image features | 5th percentile | lower | 8,794 / 26,841 | 0.22 / 0.01 | 8,404 |
| Size | perceptron on image features | 5th percentile | upper | 14,305 / 26,150 | 0.25 / 0.01 | 12,891 |
| Size | perceptron on image features | 10th percentile | lower | 3,862 / 26,841 | 0.25 / 0.03 | 3,636 |
| Size | perceptron on image features | 10th percentile | upper | 8,825 / 26,150 | 0.38 / 0.03 | 7,087 |
| Color variegation | weighted toward the other four concepts, full population | none | lower / upper | 27,316 / 25,451 | 1.66 / 0.24 | 228 / 6,501 |
| Size | weighted toward the other four concepts, full population | none | lower / upper | 26,841 / 26,150 | 1.76 / 1.45 | 251 / 7,455 |

**TABLE S69. Learned contrasts on PAD-UFES-20.**

| Feature | Δ_M0 [95% interval] | Δ_M2 [95% interval] | Category by point estimates | Share of resamples with opposite signs |
| --- | --- | --- | --- | ---: |
| Itch | +1.57 [1.04, 2.35] | +0.91 [0.27, 1.66] | attenuation | 0.00 |
| Grew | +2.64 [2.07, 3.39] | +2.32 [1.65, 3.28] | attenuation | 0.00 |
| Hurt | +3.35 [2.58, 4.37] | +1.76 [1.13, 2.74] | attenuation | 0.00 |
| Changed | +1.76 [0.51, 3.00] | +0.99 [−0.18, 2.19] | attenuation | 0.04 |
| Bleeding | +3.71 [3.18, 4.59] | +2.36 [1.86, 3.14] | attenuation | 0.00 |
| Elevation | +2.96 [2.36, 3.81] | +2.37 [1.80, 3.14] | attenuation | 0.00 |
| Image color variegation | +2.06 [1.47, 2.84] | +0.70 [0.22, 1.23] | attenuation | 0.00 |
| Image lesion-skin contrast | −0.06 [−0.64, 0.52] | +0.06 [−0.31, 0.59] | unresolved (Δ_M0 near 0) | 0.28 |
| Image asymmetry | +0.53 [−0.11, 1.13] | +0.21 [−0.26, 0.61] | attenuation | 0.19 |
| Image border irregularity | +0.73 [0.02, 1.33] | +0.09 [−0.50, 0.49] | attenuation | 0.39 |

**TABLE S70. The eleven PAD-UFES-20 features in the plane of Lemma 1.**

| Feature | Images compared | θ = log OR_D [95% interval] | δ = log *B* [95% interval] | Verified-only log OR_{D\|S} [95% interval] | Region of Lemma 1 at the point estimates | Resamples with reversed sign |
| --- | ---: | --- | --- | --- | --- | ---: |
| itch | 2,292 | +0.86 [0.64, 1.07] | +0.117 [−0.142, 0.390] | +0.74 [0.38, 1.07] | attenuation | 0.000 |
| grew | 1,896 | +1.74 [1.48, 2.01] | +0.175 [−0.180, 0.489] | +1.56 [1.14, 2.00] | attenuation | 0.000 |
| hurt | 2,288 | +2.29 [1.93, 2.68] | +1.188 [0.861, 1.453] | +1.10 [0.65, 1.65] | attenuation | 0.000 |
| changed | 1,902 | +1.53 [1.13, 1.99] | +0.916 [0.381, 1.263] | +0.61 [0.07, 1.35] | attenuation | 0.010 |
| bleed | 2,292 | +2.33 [2.02, 2.67] | +0.759 [0.340, 1.092] | +1.57 [1.15, 2.11] | attenuation | 0.000 |
| elevation | 2,296 | +1.67 [1.43, 1.92] | +0.285 [0.033, 0.550] | +1.38 [1.06, 1.73] | attenuation | 0.000 |
| age, upper against lower tertile | 1,584 | +0.76 [0.49, 1.02] | +0.294 [−0.037, 0.614] | +0.46 [0.06, 0.86] | attenuation | 0.008 |
| image color variegation | 1,532 | +2.01 [1.77, 2.27] | +0.750 [0.460, 1.044] | +1.26 [0.87, 1.65] | attenuation | 0.000 |
| image lesion-skin contrast | 1,532 | −0.15 [−0.36, 0.07] | +0.002 [−0.294, 0.293] | −0.15 [−0.52, 0.20] | amplification | 0.181 |
| image asymmetry | 1,532 | +0.57 [0.37, 0.78] | +0.266 [−0.022, 0.552] | +0.30 [−0.06, 0.66] | attenuation | 0.045 |
| image border irregularity | 1,532 | +0.39 [0.18, 0.64] | +0.130 [−0.122, 0.410] | +0.26 [−0.09, 0.60] | attenuation | 0.065 |

**TABLE S71. Clipped plug-in endpoints for the disease target on the learner's scale.**

| Features | Upper bound on disease risk | Concept | [ψ̂_L^ε, ψ̂_U^ε] at *s*_min = 0.5 | at *s*_min = 0.7 | at *s*_min = 0.9 | Plug-in tipping floor |
| --- | --- | --- | --- | --- | --- | ---: |
| tabular | *p̄* with σ̂ on the same input | Color variegation | [0.28, 1.67] | [0.62, 1.33] | [0.87, 1.08] | 0.38 |
| tabular | *p̄* with σ̂ on the same input | Size | [−0.07, 1.32] | [0.27, 0.98] | [0.52, 0.73] | 0.54 |
| tabular | *p̄* with σ̂ on the same input | Lesion-skin contrast | [−0.19, 1.20] | [0.14, 0.86] | [0.40, 0.61] | 0.61 |
| image | min{*q̂*/*s*_min, 1} | Color variegation | [0.04, 1.43] | [0.38, 1.09] | [0.63, 0.84] | 0.49 |
| image | min{*q̂*/*s*_min, 1} | Size | [0.00, 1.39] | [0.34, 1.06] | [0.59, 0.80] | 0.50 |
| image | min{*q̂*/*s*_min, 1} | Lesion-skin contrast | [−0.24, 1.15] | [0.09, 0.81] | [0.35, 0.56] | 0.64 |

**TABLE S72. Clipped plug-in endpoints without a floor on malignant verification.**

| Features | Concept | Estimate of *q* | Δ̂_q | [ψ̂_L^ε, ψ̂_U^ε] without a floor | The same, bound capped at 0.99 | Test lesions with bound ≥ 0.99, lower / upper tertile (percent) | Test lesions at the upper clip, lower / upper tertile (percent) |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| tabular | Color variegation | perceptron, Platt | 0.98 | [−18.1, 16.9] | [−13.0, 13.9] | 98.6 / 91.1 | 18.5 / 9.5 |
| tabular | Color variegation | perceptron, isotonic | 1.29 | [−18.6, 18.3] | [−14.2, 15.4] | 98.6 / 91.2 | 11.6 / 8.6 |
| tabular | Color variegation | gradient boosting, Platt | 0.30 | [−21.3, 16.8] | [−11.4, 11.6] | 98.5 / 89.3 | 81.0 / 34.1 |
| tabular | Size | perceptron, Platt | 0.63 | [−18.2, 16.9] | [−13.2, 13.8] | 98.3 / 91.0 | 19.1 / 9.0 |
| tabular | Size | perceptron, isotonic | 0.87 | [−18.8, 18.2] | [−14.4, 15.2] | 98.3 / 91.2 | 12.1 / 8.1 |
| tabular | Size | gradient boosting, Platt | 0.31 | [−20.8, 17.6] | [−11.4, 11.6] | 98.2 / 89.3 | 76.4 / 42.6 |
| tabular | Lesion-skin contrast | perceptron, Platt | 0.50 | [−18.4, 16.7] | [−13.4, 13.9] | 98.7 / 91.3 | 17.3 / 7.6 |
| tabular | Lesion-skin contrast | perceptron, isotonic | 0.68 | [−19.0, 18.0] | [−14.7, 15.3] | 98.7 / 91.4 | 11.2 / 6.7 |
| tabular | Lesion-skin contrast | gradient boosting, Platt | 0.17 | [−21.2, 16.8] | [−11.5, 11.6] | 98.4 / 90.1 | 79.5 / 33.5 |
| image | Color variegation | perceptron, Platt | 0.73 | [−15.5, 15.3] | [−11.9, 12.6] | 98.7 / 94.0 | 7.4 / 7.2 |
| image | Color variegation | perceptron, isotonic | 0.56 | [−15.9, 15.2] | [−11.9, 12.4] | 98.7 / 93.8 | 13.5 / 9.0 |
| image | Color variegation | gradient boosting, Platt, PCA-64 | 0.15 | [−18.1, 15.6] | [−11.5, 11.6] | 97.1 / 91.1 | 46.4 / 23.8 |
| image | Size | perceptron, Platt | 0.70 | [−15.3, 15.4] | [−11.9, 12.6] | 98.7 / 93.8 | 7.2 / 7.3 |
| image | Size | perceptron, isotonic | 0.57 | [−15.6, 15.4] | [−11.8, 12.4] | 98.6 / 93.7 | 12.2 / 10.4 |
| image | Size | gradient boosting, Platt, PCA-64 | 0.19 | [−17.6, 16.1] | [−11.5, 11.6] | 97.1 / 90.1 | 42.0 / 28.5 |
| image | Lesion-skin contrast | perceptron, Platt | 0.45 | [−15.6, 15.0] | [−12.1, 12.5] | 98.6 / 93.8 | 7.6 / 6.0 |
| image | Lesion-skin contrast | perceptron, isotonic | 0.33 | [−15.9, 15.0] | [−12.0, 12.3] | 98.6 / 93.6 | 13.0 / 8.1 |
| image | Lesion-skin contrast | gradient boosting, Platt, PCA-64 | 0.05 | [−18.0, 15.4] | [−11.6, 11.6] | 96.5 / 91.5 | 44.9 / 22.5 |

**TABLE S73. Plug-in tipping floor from the stratum formula and an estimated-weight approximation.**

| Features | Concept | Agreement of estimated weight sign with observed stratum | Stratum formula on the test sample: point floor / stability threshold, test patients resampled | Estimated-weight version: point floor / stability threshold, test patients resampled |
| --- | --- | ---: | --- | --- |
| tabular | Color variegation | 1.00 | 0.38 / 0.47 | 0.38 / 0.47 |
| tabular | Size | 1.00 | 0.54 / 0.63 | 0.54 / 0.63 |
| tabular | Lesion-skin contrast | 1.00 | 0.61 / 0.80 | 0.61 / 0.80 |
| image | Color variegation | 0.79 | 0.49 / 0.54 | 0.29 / 0.34 |
| image | Size | 0.74 | 0.50 / 0.55 | 0.24 / 0.29 |
| image | Lesion-skin contrast | 0.87 | 0.64 / 0.74 | 0.55 / 0.66 |

**TABLE S74. Lower-tertile lesions with *q̂* ≥ *s* at the point floor, and lesions whose final bound reaches the upper clip.**

| Features | Estimate of *q* | Concept | Point tipping floor | Lesions with *q̂* ≥ *s* at that floor, seeds 0 / 1 / 2 | Of these, final bound before clipping at or above 1 − ε, seeds 0 / 1 / 2 | Part of the lower-stratum mean from lesions with *q̂* ≥ *s*, largest over seeds |
| --- | --- | --- | ---: | --- | --- | ---: |
| tabular | perceptron, Platt | Color variegation | 0.38 | 2 / 1 / 1 | 1 / 0 / 0 | 0.0006 |
| tabular | perceptron, Platt | Size | 0.54 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 |
| tabular | perceptron, isotonic | Color variegation | 0.28 | 2 / 0 / 3 | 1 / 0 / 2 | 0.0012 |
| tabular | perceptron, isotonic | Size | 0.43 | 2 / 0 / 2 | 1 / 0 / 1 | 0.0007 |
| tabular | gradient boosting, Platt | Color variegation | 0.75 | 6 / 9 / 3 | 6 / 9 / 3 | 0.0053 |
| tabular | gradient boosting, Platt | Size | 0.74 | 7 / 9 / 5 | 7 / 9 / 5 | 0.0054 |
| image | perceptron, Platt | Color variegation | 0.49 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 |
| image | perceptron, Platt | Size | 0.50 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 |
| image | perceptron, isotonic | Color variegation | 0.58 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 |
| image | perceptron, isotonic | Size | 0.57 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0000 |
| image | gradient boosting, Platt | Color variegation | 0.87 | 1 / 0 / 0 | 1 / 0 / 0 | 0.0006 |
| image | gradient boosting, Platt | Size | 0.83 | 1 / 0 / 0 | 1 / 0 / 0 | 0.0006 |

**TABLE S75. Fit of the estimates of *q* on the test population.**

| Features | Estimate of *q* | Log-loss | Brier | Predicted risk below 0.0005: lesions; expected / observed malignant | 0.0005 to 0.002 | 0.002 to 0.01 | Above 0.01 |
| --- | --- | ---: | ---: | --- | --- | --- | --- |
| tabular | perceptron, Platt | 0.00582 | 0.000979 | 62,003; 6.5 / 5.3 | 10,080; 10.0 / 15.0 | 4,812; 20.9 / 17.3 | 1,731; 53.3 / 41.3 |
| tabular | perceptron, isotonic | 0.00598 | 0.000987 | 65,733; 4.4 / 9.0 | 6,641; 6.6 / 12.7 | 4,452; 24.9 / 16.7 | 1,800; 64.4 / 40.7 |
| tabular | gradient boosting, Platt | 0.00740 | 0.001051 | 9,642; 2.2 / 2.7 | 66,182; 62.9 / 42.3 | 2,468; 8.3 / 22.0 | 332; 25.2 / 12.0 |
| tabular | perceptron, uncalibrated | 0.00583 | 0.000980 | 64,099; 5.9 / 6.7 | 8,680; 8.6 / 14.7 | 4,255; 18.5 / 17.7 | 1,591; 50.6 / 40.0 |
| image | perceptron, Platt | 0.00713 | 0.000999 | 40,705; 7.3 / 9.7 | 24,370; 25.4 / 20.3 | 12,398; 50.5 / 31.7 | 1,152; 16.5 / 17.3 |
| image | perceptron, isotonic | 0.00714 | 0.001002 | 35,376; 6.6 / 8.0 | 33,261; 31.0 / 26.7 | 9,266; 42.4 / 30.7 | 723; 25.0 / 13.7 |
| image | gradient boosting, Platt | 0.00752 | 0.001031 | 10,040; 2.3 / 3.3 | 64,786; 62.6 / 45.0 | 3,434; 10.8 / 22.7 | 365; 35.1 / 8.0 |
| image | perceptron, uncalibrated | 0.00802 | 0.001024 | 64,875; 3.6 / 29.7 | 6,966; 7.2 / 9.3 | 4,638; 20.9 / 16.0 | 2,146; 66.6 / 24.0 |

**TABLE S76. Events and logit-scale mean of *q* in the outer tertiles of color variegation.**

| Features | Estimate of *q* | Tertile | Lesions | Observed malignant | Expected (sum of *q*) | Mean *q* | Mean logit *q* | Share with *q* < 0.0005 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| tabular | perceptron, Platt | lower | 27,316 | 25 | 26.9 | 0.00098 | −9.41 | 0.82 |
| tabular | perceptron, Platt | upper | 25,451 | 47 | 53.6 | 0.00211 | −8.44 | 0.66 |
| tabular | perceptron, isotonic | lower | 27,316 | 25 | 25.3 | 0.00092 | −10.89 | 0.87 |
| tabular | perceptron, isotonic | upper | 25,451 | 47 | 58.7 | 0.00231 | −9.60 | 0.73 |
| tabular | gradient boosting, Platt | lower | 27,316 | 25 | 34.4 | 0.00126 | −7.12 | 0.16 |
| tabular | gradient boosting, Platt | upper | 25,451 | 47 | 36.7 | 0.00144 | −6.82 | 0.06 |
| image | perceptron, Platt | lower | 27,316 | 25 | 26.6 | 0.00098 | −8.06 | 0.61 |
| image | perceptron, Platt | upper | 25,451 | 47 | 42.5 | 0.00167 | −7.32 | 0.40 |
| image | perceptron, isotonic | lower | 27,316 | 25 | 27.2 | 0.00099 | −7.83 | 0.55 |
| image | perceptron, isotonic | upper | 25,451 | 47 | 42.8 | 0.00168 | −7.27 | 0.34 |
| image | gradient boosting, Platt | lower | 27,316 | 25 | 28.3 | 0.00104 | −7.08 | 0.15 |
| image | gradient boosting, Platt | upper | 25,451 | 47 | 37.0 | 0.00145 | −6.93 | 0.10 |

**TABLE S77. Lesions with *q̂* below 5 × 10⁻⁴ in the outer tertiles of color variegation.**

| Features | Estimate of *q* | Tertile | Share with *q̂* < 5 × 10⁻⁴ | Expected events there / in the tertile | Observed events in the tertile | Its part of the mean logit *q̂* / mean logit *q̂* | Δ̂_q (part from *q̂* < 5 × 10⁻⁴) | Mean 1/*q̂* in the tertile |
| --- | --- | --- | ---: | --- | ---: | --- | --- | ---: |
| tabular | perceptron, Platt | lower | 82.2 percent | 2.2 / 26.9 | 25 | −8.28 / −9.41 | 0.98 (+1.87) | 88,645 |
| tabular | perceptron, Platt | upper | 66.3 percent | 2.1 / 53.6 | 47 | −6.41 / −8.44 |  | 38,078 |
| tabular | perceptron, isotonic | lower | 86.7 percent | 1.5 / 25.3 | 25 | −10.07 / −10.89 | 1.29 (+2.07) | 459,072 |
| tabular | perceptron, isotonic | upper | 72.5 percent | 1.6 / 58.7 | 47 | −8.00 / −9.60 |  | 303,071 |
| tabular | gradient boosting, Platt | lower | 16.1 percent | 1.8 / 34.4 | 25 | −1.27 / −7.12 | 0.30 (+0.77) | 1,460 |
| tabular | gradient boosting, Platt | upper | 6.3 percent | 0.6 / 36.7 | 47 | −0.49 / −6.82 |  | 1,044 |
| image | perceptron, Platt | lower | 61.5 percent | 2.8 / 26.6 | 25 | −5.56 / −8.06 | 0.73 (+2.05) | 7,378 |
| image | perceptron, Platt | upper | 39.7 percent | 2.0 / 42.5 | 47 | −3.51 / −7.32 |  | 4,291 |
| image | perceptron, isotonic | lower | 54.6 percent | 2.7 / 27.2 | 25 | −4.77 / −7.83 | 0.56 (+1.86) | 4,288 |
| image | perceptron, isotonic | upper | 33.5 percent | 1.7 / 42.8 | 47 | −2.90 / −7.27 |  | 2,830 |
| image | gradient boosting, Platt | lower | 14.7 percent | 1.4 / 28.3 | 25 | −1.17 / −7.08 | 0.15 (+0.34) | 1,437 |
| image | gradient boosting, Platt | upper | 10.4 percent | 1.0 / 37.0 | 47 | −0.83 / −6.93 |  | 1,894 |

**TABLE S78. Plug-in tipping floor under calibration and nuisance choices.**

| Estimate of *q* | tabular, color | tabular, size | tabular, contrast | image, color | image, size | image, contrast |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| uncalibrated M0 | 0.37 | 0.53 | 0.60 | 0.17 | 0.18 | 0.33 |
| Platt | 0.38 | 0.54 | 0.61 | 0.49 | 0.50 | 0.64 |
| isotonic | 0.28 | 0.43 | 0.51 | 0.58 | 0.57 | 0.72 |
| beta calibration | 0.38 | 0.54 | 0.61 | 0.48 | 0.50 | 0.64 |
| Platt, winsorized at 1 and 99 percent | 0.39 | 0.54 | 0.61 | 0.49 | 0.51 | 0.64 |

**TABLE S79. Smallest floor in the low-propensity region that keeps ψ̂_L^ε positive.**

| Features | Concept | Low-propensity region | *s*_low needed at *s*_high = 0.5 / 0.6 / 0.7 / 0.8 / 0.9 / 1.0 |
| --- | --- | --- | --- |
| tabular | Color variegation | below the 1st percentile, 32 percent of test lesions | 0.30 / 0.25 / 0.25 / 0.20 / 0.20 / 0.20 |
| tabular | Color variegation | below the 5th percentile, 64 percent of test lesions | 0.40 / 0.35 / 0.35 / 0.35 / 0.35 / 0.35 |
| tabular | Size | below the 1st percentile, 32 percent of test lesions | 0.60 / 0.50 / 0.40 / 0.35 / 0.30 / 0.30 |
| tabular | Size | below the 5th percentile, 64 percent of test lesions | 0.55 / 0.55 / 0.50 / 0.50 / 0.50 / 0.50 |
| tabular | Lesion-skin contrast | below the 1st percentile, 32 percent of test lesions | 0.75 / 0.65 / 0.55 / 0.45 / 0.40 / 0.35 |
| tabular | Lesion-skin contrast | below the 5th percentile, 64 percent of test lesions | 0.65 / 0.65 / 0.60 / 0.60 / 0.60 / 0.55 |
| image | Color variegation | below the 1st percentile, 32 percent of test lesions | 0.50 / 0.40 / 0.35 / 0.35 / 0.30 / 0.25 |
| image | Color variegation | below the 5th percentile, 64 percent of test lesions | 0.50 / 0.50 / 0.45 / 0.45 / 0.45 / 0.45 |
| image | Size | below the 1st percentile, 32 percent of test lesions | 0.50 / 0.45 / 0.35 / 0.30 / 0.30 / 0.25 |
| image | Size | below the 5th percentile, 64 percent of test lesions | 0.50 / 0.50 / 0.50 / 0.45 / 0.45 / 0.45 |
| image | Lesion-skin contrast | below the 1st percentile, 32 percent of test lesions | 0.85 / 0.70 / 0.60 / 0.50 / 0.45 / 0.40 |
| image | Lesion-skin contrast | below the 5th percentile, 64 percent of test lesions | 0.70 / 0.65 / 0.65 / 0.65 / 0.60 / 0.60 |

**TABLE S80. Learned contrasts under three codings of indeterminate histopathology.**

| Features | Concept | M0 | M2 | M2 without indeterminate | M0, indeterminate as malignant | M2, indeterminate as malignant |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| tabular | Color variegation | +1.02 | −0.95 | −1.19 | +1.26 | −0.90 |
| tabular | Size | +0.65 | −0.46 | −0.64 | +0.66 | −0.64 |
| tabular | Lesion-skin contrast | +0.52 | −1.50 | −1.86 | +0.90 | −1.28 |
| tabular | Asymmetry | −0.29 | +1.36 | +1.61 | −0.41 | +1.05 |
| tabular | Border irregularity | −0.19 | +1.51 | +1.78 | −0.41 | +1.11 |
| image | Color variegation | +1.64 | −0.66 | −0.66 | +1.17 | −0.65 |
| image | Size | +1.56 | −0.32 | −0.33 | +0.96 | −0.35 |
| image | Lesion-skin contrast | +1.01 | −1.07 | −1.06 | +0.75 | −1.09 |
| image | Asymmetry | −0.50 | +1.09 | +1.07 | −0.42 | +1.12 |
| image | Border irregularity | −0.09 | +1.18 | +1.15 | −0.18 | +1.21 |

**TABLE S81. Histopathology diagnoses of biopsied lesions.**

| Group | Malignant | Benign, biopsied | Indeterminate, biopsied |
| --- | ---: | ---: | ---: |
| training patients | 222 | 330 | 70 |
| validation patients | 92 | 116 | 23 |
| test patients | 79 | 115 | 21 |
| Color variegation, lower tertile | 118 | 71 | 29 |
| Color variegation, upper tertile | 232 | 428 | 68 |
| Size, lower tertile | 122 | 95 | 34 |
| Size, upper tertile | 241 | 402 | 62 |

**TABLE S82. Marginal analysis under three codings of indeterminate histopathology.**

| Concept | Coding | RR [95% interval] | Verified-only log OR [95% interval] | *B*_V | 95% joint resampling threshold |
| --- | --- | --- | --- | ---: | ---: |
| Color variegation | binary rule of the release | 1.97 [1.48, 2.59] | −0.93 [−1.26, −0.57] | 4.96 | 0.65 |
| Color variegation | indeterminate as unverified | 1.97 [1.48, 2.59] | −1.12 [−1.50, −0.75] | 6.03 | 0.65 |
| Color variegation | indeterminate as malignant | 2.04 [1.58, 2.63] | −1.08 [−1.46, −0.71] | 6.04 | 0.65 |
| Size | binary rule of the release | 1.98 [1.54, 2.59] | −0.60 [−0.92, −0.27] | 3.60 | 0.65 |
| Size | indeterminate as unverified | 1.98 [1.54, 2.59] | −0.76 [−1.11, −0.40] | 4.24 | 0.65 |
| Size | indeterminate as malignant | 1.94 [1.56, 2.47] | −0.78 [−1.11, −0.44] | 4.24 | 0.65 |
| Lesion-skin contrast | binary rule of the release | 1.34 [1.01, 1.82] | −1.30 [−1.63, −0.95] | 4.93 | 0.95 |
| Lesion-skin contrast | indeterminate as unverified | 1.34 [1.01, 1.82] | −1.53 [−1.91, −1.16] | 6.22 | 0.95 |
| Lesion-skin contrast | indeterminate as malignant | 1.51 [1.16, 1.98] | −1.41 [−1.77, −1.06] | 6.22 | 0.85 |

**TABLE S83. Site standardization with common weights on both sides.**

| Quantity | Color variegation | Size |
| --- | --- | --- |
| Sites used | 6 | 6 |
| Excluded | Site 3 | Site 3 |
| Standardized RR_Y [95% resampling quantile interval, adaptive mixture] | 2.02 [1.53, 2.65] | 2.12 [1.66, 2.77] |
| Point floor | 0.49 | 0.47 |
| Standardized verified-only log RR [95% resampling quantile interval, adaptive mixture] | −0.50 [−0.70, −0.30] | −0.33 [−0.54, −0.12] |
| Threshold, adaptive mixture | 0.63 | 0.59 |
| Fixed mixture: determined resamples | 1,728 of 2,000 | 1,905 of 2,000 |
| Fixed mixture: largest joint count among determined / of all 2,000 | 1,728 of 1,728 / 1,728 of 2,000 | 1,900 of 1,905 / 1,900 of 2,000 |
| Fixed mixture: smallest floor met by all determined resamples | 0.77 | none |
| Fixed mixture: threshold [share of Monte Carlo resamples reaching 95 percent] | none [0.00] | 0.72 [0.52] |
| Weights of Sites 1, 2, 4, 5, 6, 7 | 0.07 / 0.27 / 0.14 / 0.32 / 0.16 / 0.03 | 0.07 / 0.27 / 0.14 / 0.32 / 0.16 / 0.03 |

**TABLE S84. Marginal analysis by acquisition site.**

| Concept | Site | Malignant, lower / upper tertile | Biopsied recorded negatives, lower / upper | RR_Y | Floor 1/RR_Y | Verified-only log OR | 95% joint resampling threshold without this site |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Color variegation | Site 1 | 4 / 25 | 1 / 27 | 9.35 | 0.11 | −1.46 | 0.69 |
| Color variegation | Site 2 | 10 / 56 | 5 / 77 | 6.35 | 0.16 | −1.01 | 0.76 |
| Color variegation | Site 3 | 0 / 5 | 0 / 15 | none | none | not estimable | 0.62 |
| Color variegation | Site 4 | 35 / 33 | 28 / 86 | 1.31 | 0.76 | −1.18 | 0.58 |
| Color variegation | Site 5 | 65 / 93 | 47 / 183 | 1.26 | 0.79 | −1.00 | 0.40 |
| Color variegation | Site 6 | 3 / 9 | 18 / 102 | 2.22 | 0.45 | −0.64 | 0.62 |
| Color variegation | Site 7 | 1 / 11 | 1 / 6 | 10.08 | 0.10 | +0.61 | 0.63 |
| Color variegation | standardized across sites | | | 2.05 [1.56, 2.75] | | −1.02 [−1.40, −0.66] | 0.62 (all sites) |
| Size | Site 1 | 6 / 25 | 5 / 23 | 4.84 | 0.21 | −0.10 | 0.61 |
| Size | Site 2 | 9 / 56 | 5 / 77 | 5.33 | 0.19 | −0.91 | 0.67 |
| Size | Site 3 | 0 / 5 | 0 / 15 | none | none | not estimable | 0.58 |
| Size | Site 4 | 36 / 34 | 36 / 77 | 1.51 | 0.66 | −0.82 | 0.54 |
| Size | Site 5 | 67 / 99 | 54 / 175 | 1.52 | 0.66 | −0.79 | 0.43 |
| Size | Site 6 | 3 / 9 | 27 / 93 | 2.63 | 0.38 | −0.14 | 0.58 |
| Size | Site 7 | 1 / 13 | 2 / 4 | 10.49 | 0.10 | +1.87 | 0.59 |
| Size | standardized across sites | | | 2.15 [1.67, 2.82] | | −0.68 [−1.04, −0.36] | 0.58 (all sites) |

**TABLE S85. Marginal risk ratio of the recorded label between the outer tertiles.**

| Population | Concept | Malignant, lower / upper tertile | RR_Y [95% interval] | Floor 1/RR_Y | Floor 1/(5th percentile of RR_Y) | Verified-only log OR [95% interval] | 95% joint resampling threshold | Largest *A* at 95% | *B*_V [95% interval] |
| --- | --- | --- | --- | ---: | ---: | --- | ---: | ---: | --- |
| whole cohort | Color variegation | 118 / 232 | 1.97 [1.48, 2.59] | 0.51 | 0.64 | −0.93 [−1.26, −0.57] | 0.65 | 1.55 | 4.96 [3.94, 6.25] |
| whole cohort | Size | 122 / 241 | 1.98 [1.54, 2.59] | 0.51 | 0.62 | −0.60 [−0.92, −0.27] | 0.65 | 1.60 | 3.60 [2.94, 4.45] |
| whole cohort | Lesion-skin contrast | 128 / 172 | 1.34 [1.01, 1.82] | 0.74 | 0.95 | −1.30 [−1.63, −0.95] | 0.95 | 1.05 | 4.93 [3.89, 6.28] |
| whole cohort | Asymmetry | 121 / 151 | 1.25 [0.93, 1.66] | 0.80 | none | +1.37 [1.03, 1.70] | none | none | 0.32 [0.25, 0.40] |
| whole cohort | Border irregularity | 97 / 158 | 1.63 [1.23, 2.18] | 0.61 | 0.78 | +1.62 [1.28, 1.97] | none | none | 0.32 [0.26, 0.40] |
| test population | Color variegation | 25 / 47 | 2.02 [1.11, 4.13] | 0.50 | 0.82 | −0.79 [−1.61, 0.00] | 0.95 | 1.10 | 4.44 [2.89, 7.91] |
| test population | Size | 25 / 45 | 1.85 [1.04, 3.68] | 0.54 | 0.89 | −0.52 [−1.30, 0.24] | none | none | 3.12 [2.08, 5.08] |
| test population | Lesion-skin contrast | 21 / 34 | 1.75 [0.89, 4.21] | 0.57 | none | −0.91 [−1.80, 0.03] | none | none | 4.38 [2.82, 7.75] |
| test population | Asymmetry | 23 / 35 | 1.41 [0.78, 2.47] | 0.71 | none | +1.31 [0.61, 2.07] | none | none | 0.38 [0.22, 0.61] |
| test population | Border irregularity | 15 / 35 | 2.13 [1.20, 4.15] | 0.47 | 0.76 | +2.02 [1.28, 2.87] | none | none | 0.28 [0.16, 0.47] |
