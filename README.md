# Problem Set 4: Does the job-placement programme raise earnings?

ECON 5200. I build a simulated labour market where I know the true effect of a job-placement programme, then try to recover it three ways: covariate adjustment, instrumental variables (distance to the nearest office), and a regression discontinuity (an eligibility cutoff on prior earnings). Everything is in one notebook and runs from a fixed seed, so the numbers below reproduce exactly.

## Files

| File | What it is |
|---|---|
| `Econ_5200_PS4.ipynb` | The full problem set: world, the three strategies, diagnostics, the module, the specification curve and the board memo. |
| `src/identification.py` | The module with the three estimators (`adjust_effect`, `iv_effect`, `rd_effect`) and their checks. The notebook writes this file itself, in the cell headed `%%writefile`. |
| `ai-appendix.md` | The record of my AI exchange for Task 4.1: both prompt versions, the raw replies including code I did not use, and my changes. |

## How to run

Open the notebook in Colab and choose Runtime, then Restart and run all. The first cells install `linearmodels`, `rdrobust` and `rddensity` and create the `src` folder. The seed is 10 and money is in $1,000s. The last code cell, "Truth and headline numbers", prints every planted parameter and every number used in the memo, each beside the cell that produced it.

## Headline results

The true average effect I planted is 2.0, which is $2,000 per worker.

| Method | Estimate | What it is compared with |
|---|---|---|
| Naive gap (enrolled minus not) | -4.90 | True average effect 2.00 |
| Adjusting for observed traits | 5.31 | True average effect 2.00 |
| IV, distance to office | 3.27 (robust se 0.56, office-clustered se 3.53) | True effect for distance compliers 2.34 |
| RD at the cutoff | 1.55 (robust 95% CI -0.01 to 2.74) | True effect for compliers at the cutoff 2.33 |

The naive and adjusted estimates miss in opposite directions because unobserved motivation and targeting on prior earnings pull them apart. The IV and RD estimates are closer to the truth, and each applies to a specific group (workers whose enrolment depends on distance, and workers near the cutoff), not to everyone. The RD interval only just includes zero, and the IV estimate is much less precise once standard errors are clustered by office.

The specification curve (27 specifications) gives these ranges: adjustment -5.31 to 5.27, IV 2.33 to 3.30, RD 1.50 to 1.96. The biggest swing within adjustment is whether prior earnings is controlled for, so the design assumption has to be defended, not the tuning choices.

## AI use

The Phase 4 specification-curve code came from an AI assistant. The full exchange is in `ai-appendix.md`, linked from the notebook.
