"""Three methods for estimating a programme effect, all using the same interface.

Each estimator takes a data frame and column names as inputs and returns a dictionary containing the same three keys: "estimate", "se" and "n".
The checks at the bottom test each estimator using simulated data where its own assumptions hold."""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from linearmodels.iv import IV2SLS
from rdrobust import rdrobust


def adjust_effect(df: pd.DataFrame, outcome: str, treatment: str, covariates: list) -> dict:
    """Selection on observables: OLS of the outcome on the treatment and the covariates."""
    formula = outcome + " ~ " + " + ".join([treatment] + list(covariates))
    fit = smf.ols(formula, data=df).fit()
    return {"estimate": float(fit.params[treatment]), "se": float(fit.bse[treatment]), "n": int(fit.nobs)}


def iv_effect(df: pd.DataFrame, outcome: str, treatment: str, instrument: str, covariates: list) -> dict:
    """2SLS: the treatment instrumented by the instrument, covariates in both stages."""
    right_side = " + ".join(["1"] + list(covariates))
    formula = f"{outcome} ~ {right_side} + [{treatment} ~ {instrument}]"
    fit = IV2SLS.from_formula(formula, data=df).fit()
    return {"estimate": float(fit.params[treatment]), "se": float(fit.std_errors[treatment]), "n": int(fit.nobs)}


def rd_effect(df: pd.DataFrame, outcome: str, treatment: str, running: str, cutoff: float,
              eligible_below: bool = True, h: float = None) -> dict:
    """Fuzzy RD using rdrobust: the jump in the outcome divided by the jump in programme take-up.

If eligibility falls below the cutoff, the running variable is reversed (cutoff − running), so the jump is always eligible minus ineligible.
The estimate is conventional, while the standard error is robust, providing a more cautious measure of uncertainty."""
    if eligible_below:
        x = cutoff - df[running]
    else:
        x = df[running] - cutoff
    if h is None:
        fit = rdrobust(y=df[outcome], x=x, c=0, fuzzy=df[treatment])
    else:
        fit = rdrobust(y=df[outcome], x=x, c=0, fuzzy=df[treatment], h=h)
    n_used = int(fit.N_h[0] + fit.N_h[1])
    return {"estimate": float(fit.coef.loc["Conventional", "Coeff"]),
            "se": float(fit.se.loc["Robust", "Std. Err."]), "n": n_used}


def recovers(result: dict, truth: float, k: float = 4) -> bool:
    """True when the estimate is within k standard errors of the truth."""
    return abs(result["estimate"] - truth) <= k * result["se"]



def world_observed(seed: int, n: int = 5000) -> tuple:
    """Enrolment depends only on observed x, so adjustment should recover the average effect."""
    r = np.random.default_rng(seed)
    x = r.normal(0, 1, n)
    enrol = (0.8 * x + r.normal(0, 1, n) > 0).astype(int)
    effect = 2.0 + r.normal(0, 0.5, n)
    earn = 30 + 3 * x + effect * enrol + r.normal(0, 3, n)
    df = pd.DataFrame({"x": x, "enrol": enrol, "earn": earn})
    return df, effect.mean()


def world_iv(seed: int, n: int = 5000) -> tuple:
    """Motivation is hidden, but the instrument is drawn by lottery, so 2SLS should work."""
    r = np.random.default_rng(seed)
    motivation = r.normal(0, 1, n)
    near = (r.random(n) < 0.5).astype(int)
    pull = -0.5 + 0.8 * motivation + r.normal(0, 1, n)
    enrol = (pull + 1.0 * near > 0).astype(int)
    effect = 2.0 + 0.5 * motivation
    earn = 30 + 3 * motivation + effect * enrol + r.normal(0, 3, n)
    compliers = (pull <= 0) & (pull + 1.0 > 0)
    df = pd.DataFrame({"motivation": motivation, "near": near, "enrol": enrol, "earn": earn})
    return df, effect[compliers].mean()


def world_rd(seed: int, n: int = 20000) -> tuple:
    """Eligibility below 20 raises enrolment but since nothing else jumps there RD should work."""
    r = np.random.default_rng(seed)
    motivation = r.normal(0, 1, n)
    prior = r.uniform(0, 40, n)
    eligible = (prior < 20).astype(int)
    pull = -0.5 + 0.8 * motivation + r.normal(0, 1, n)
    enrol = (pull + 1.5 * eligible > 0).astype(int)
    effect = 2.0 + 0.05 * (20 - prior) + 0.5 * motivation
    earn = 20 + 0.5 * prior + 3 * motivation + effect * enrol + r.normal(0, 3, n)
    compliers = (pull <= 0) & (pull + 1.5 > 0) & (np.abs(prior - 20) < 1)
    df = pd.DataFrame({"prior": prior, "eligible": eligible, "enrol": enrol, "earn": earn})
    return df, effect[compliers].mean()


def run_checks(seeds: range = range(10)) -> dict:
    """Each estimator must recover its own target across every seed, and the test will fail if it does not."""
    soo_hits, iv_hits, rd_hits = [], [], []
    for s in seeds:
        df, truth = world_observed(s)
        soo_hits.append(recovers(adjust_effect(df, "earn", "enrol", ["x"]), truth))
        df, truth = world_iv(s)
        iv_hits.append(recovers(iv_effect(df, "earn", "enrol", "near", []), truth))
        df, truth = world_rd(s)
        rd_hits.append(recovers(rd_effect(df, "earn", "enrol", "prior", 20), truth))
    assert all(soo_hits), "adjustment missed the average effect where its assumption holds"
    assert all(iv_hits), "2SLS missed the complier effect where its assumptions hold"
    assert all(rd_hits), "fuzzy RD missed the cutoff effect where its assumptions hold"

    return {"adjustment": int(sum(soo_hits)), "iv": int(sum(iv_hits)), "rd": int(sum(rd_hits)), "out of": len(seeds)}
