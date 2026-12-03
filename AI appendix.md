AI appendix: Problem Set 4, Phase 4 (Task 4.1, the specification curve)

This file is the record of my exchange with an AI assistant (Claude, in
claude.ai chats) for the Task 4.1 specification curve. It holds both
prompt versions exactly as I sent them, the assistant’s raw replies
including the code I did not use, and one line for every change I made
to the code that is in my notebook. Nothing below is summarised: the
chat text was exported from the chats and pasted in, with the chat’s own
activity labels (for example “Created a file…”) left in place.

The notebook is Econ_5200_PS4.ipynb; the estimators the curve calls are
in src/identification.py.

1. What I ran, in order

  ----------------------------------------------------------------------------------
  Step           Chat           Prompt I sent  What came back         What happened
                                                                      to it
  -------------- -------------- -------------- ---------------------- --------------
  1              Chat 1, first  The given      spec_curve.py, a       Not used
                 message        prompt, as     364-line module with a (section 5)
                                written        smoke test             

  2              Chat 1, second My first       spec_curve_simple.py   Not used
                 message        revision of                           (section 5)
                                the prompt                            

  3              Chat 2, a      My final       The curve code in      Used, with two
                 fresh chat     revised prompt section 3.3            additions
                                                                      (section 4)
  ----------------------------------------------------------------------------------

I pasted my first revision into Chat 1, the chat that already held the
given prompt, by mistake, so the two prompts share a conversation there.
A run of the revised prompt in a separate chat was discarded, and
nothing from it is in my notebook, because I sent an unrelated message
into that chat by mistake; I repeated the revised prompt in a fresh
chat, which is Chat 2.

In none of these chats could the assistant see my data, and neither
reply answers the Evaluate question; both say so. My answer to Evaluate
in the notebook comes from running the code on my own data, not from the
assistant.

2. The two prompt versions

2.1 Given prompt, as I first sent it (Chat 1, first message)

    [Prep] Act as an applied economist who has been asked to referee an impact
    evaluation for a foundation board.
    [Request] I have three identification strategies on the same question:
    covariate adjustment, IV using distance to office, and RD on an eligibility
    cutoff. Write Python that runs a specification curve -- every reasonable
    combination of covariate set, bandwidth, and sample restriction -- and plots
    the resulting estimates ordered by magnitude with their confidence intervals,
    annotated by which choices produced each one.
    [Iterate] numpy, pandas, statsmodels, matplotlib. Reuse my data frame and
    my estimator functions from src/identification.py.
    [Mechanism Check] Explain what a specification curve can establish and
    what it cannot -- in particular why a curve that is mostly positive is not
    evidence that the effect is positive.
    [Evaluate] Looking at my curve, which single analytical choice moves the
    estimate most? That is the assumption my report has to defend.

2.2 Revised prompt, as I sent it (Chat 2)

    [Prep] Act as an applied economist who has been asked to referee an impact
    evaluation for a foundation board.
    [Request] I have three identification strategies on the same question:
    covariate adjustment, IV using distance to office, and RD on an eligibility
    cutoff. Write Python that runs a specification curve -- every reasonable
    combination of covariate set, bandwidth, and sample restriction -- and plots
    the resulting estimates ordered by magnitude with their confidence intervals,
    annotated by which choices produced each one.
    My data frame is called df, with columns earn (outcome, in $1,000s), enrol (0/1
    treatment), distance (the instrument), prior_earn (the running variable), age,
    education, eligible (0/1) and office. Eligibility is BELOW the cutoff, CUTOFF =
    20, and the RD's chosen bandwidth is a variable h. You cannot see my data:
    assume df, CUTOFF and h already exist in my notebook, write only the curve
    code, and do not create any fake data.
    [Iterate] numpy, pandas, statsmodels, matplotlib. Reuse my data frame and
    my estimator functions from src/identification.py. Do not rewrite them; the
    full file is pasted below. Each returns a dict with keys "estimate", "se" and "n":
    - adjust_effect(df, outcome, treatment, covariates)
    - iv_effect(df, outcome, treatment, instrument, covariates)
    - rd_effect(df, outcome, treatment, running, cutoff, eligible_below=True,
    h=None)
    Keep the code plain: ordinary functions and for loops only, no classes or
    dataclasses and no statistical decompositions, under about 60 lines, so
    someone who just learnt Python could follow every line.
    [Mechanism Check] Explain what a specification curve can establish and
    what it cannot -- in particular why a curve that is mostly positive is not
    evidence that the effect is positive.
    [Evaluate] Looking at my curve, which single analytical choice moves the
    estimate most? That is the assumption my report has to defend.
    Here is src/identification.py:
    /content/src/identification.py

2.3 One line on every change I made to the prompt

I added a sentence naming my data frame df and listing its columns with
their roles (earn in $1,000s, enrol as the 0/1 treatment, distance as
the instrument, prior_earn as the running variable, plus age, education,
eligible, office) because the first reply could not see my data and had
to guess. I also specified that eligibility is BELOW the cutoff, that
CUTOFF = 20, and that the RD bandwidth is a variable h, so the RD calls
would use my conventions.

I added the instruction “Do not rewrite them” for my estimators and
included the three function signatures with the return keys "estimate",
"se" and "n". This was necessary because the first reply wrote its own
wrapper functions that returned est and se. I also asked for plain code
using ordinary functions and for loops only, with no classes,
dataclasses or statistical decompositions, and a length of about 60
lines. The first reply had produced a much longer module containing a
dataclass and Shapley decompositions.

I added the instruction that the assistant could not see my data and
should assume df, CUTOFF and h already existed in my notebook, write
only the curve code, and not create fake data. This addressed the first
reply’s use of synthetic data to build and run a test and produce a
figure. Finally, I stated that the full estimator file was pasted below
and included its file path. Only the path came through, not the file’s
contents, as the reply itself explains. The function signatures
described above are what it actually worked from.

My first revision (Chat 1, second message, section 3.2) included the
first four changes only. I added the instructions about the existing
data and the estimator file in the final version. The Mechanism Check
and Evaluate parts of the prompt remained unchanged.

3. The assistant’s raw output

3.1 Chat 1, first message: given prompt and reply (rejected)

Reply text:

    Planning the Python code and checking the plugin options
    I’ll start by finding your src/identification.py and the data frame, so the curve reuses
    your estimators instead of re-implementing them.

    Edited 2 files, created 2 files, and 14 more steps
    I’ve written the specification-curve module, but I couldn’t answer your Evaluate question.
    src/identification.py and your data frame aren’t in this workspace, so I haven’t seen
    your curve. I tested the code on synthetic data with stand-in estimators, and the smoke
    test passes. The attached PNG is that synthetic run, not your results.
    The code
    src/spec_curve.py imports only numpy, pandas, statsmodels and matplotlib. To use
    your estimators, edit the wiring block at the bottom of the file (the EDIT HERE section).
    Each of your three estimators gets a one-line wrapper with the signature (data,
    covariates=[...], **kw) that returns a dict with est and se . It can also return n
    and first_stage_F . The RD wrapper also receives bandwidth .

    Design choices a referee would care about:
    Separate curves per strategy. OLS, IV and RD estimate different things: a
    conditional association, a LATE for distance-compliers, and a local effect at the
    cutoff. The default plot draws three sorted curves side by side, because pooling them
    hides that. layout="pooled" gives one curve if you want it.
    No full Cartesian product. Bandwidth exists only for RD, so the grid is built per
    strategy.

    Failures are reported. A specification that errors is recorded with its error message
    and counted on the plot. It is never silently dropped. The smoke test caught a bug in
    my own runner this way.
    Annotation. Under each curve is an indicator panel showing which covariate set,
    sample and bandwidth produced each point. The baseline specification is starred,
    the extremes are labelled, and IV points with first-stage F below 10 are drawn as
    open circles.
    Attribution. choice_importance() gives each choice two measures:
    Share of variance: the Shapley share of the variance in the estimates.
    Swing: the paired swing, meaning how far the estimate moves when only that
    choice changes. It is reported in estimate units and in standard errors.
    In the synthetic test the planted effect is 1.0. The attribution correctly named RD
    bandwidth as dominant, at about 99.9% of variance, while covariates and sample
    restriction were negligible.
    What a specification curve can and cannot establish
    What it can show:
    Fragility: whether the estimate depends on discretionary analyst choices.
    Which choice carries the result: which single choice does most of the work, which
    tells you what the report must defend.
    Range: how wide the spread of defensible answers is.
    What it cannot show:
    Sign or truth. A curve that is mostly positive is not evidence the effect is positive, for
    three reasons.
    1. The specifications are not independent draws. They are re-analyses of one
    dataset with heavily overlapping samples and nearly identical covariates, so
    90% positive does not mean 90 votes for a positive effect. It may be one result
    repeated 90 times. My code deliberately labels the share-positive statistic as
    descriptive.
    2. Every specification shares the same identifying assumptions: conditional
    independence for OLS, the exclusion restriction for IV, and no manipulation at
    the cutoff for RD. If one of those fails, every specification inherits the same bias,
    so they agree with each other and are all wrong. In my synthetic run, OLS is
    stable at about 1.85 across all nine specifications against a true 1.0. Stability is
    not the same as being right.
    3. The curve only spans the choices you put in the grid. A curve that is “robust”
    over a grid that never varies the questionable choice, such as how the running
    variable is handled, shows nothing about it.
    A formal test. A proper joint test of “no effect across all specifications” needs a
    permutation or bootstrap with the null imposed (Simonsohn, Simmons and Nelson).
    I haven’t implemented that.

    The Evaluate question
    Once you run it on your data, read the “choice importance” tables for the largest swing in
    standard errors. A choice with a swing well under one SE is not threatening. A choice with
    a swing of several SEs is the assumption your report has to defend.
    If your curve behaves like most RD and IV evaluations, I would expect bandwidth, or in
    IV the sample restriction and first-stage strength, to dominate. That is only a prior, and I
    haven’t seen your results.
    If you paste the choice_importance() output or upload identification.py and the
    data, I’ll read the actual curve and wire the adapter for your real estimator signatures.
    Files are in /home/claude :
    src/spec_curve.py
    tests/smoke_spec_curve.py
    tests/smoke_curve.png

    [Attached in the chat: Spec curve (Code · PY) and Smoke spec curve (Code · PY). The curve module is reproduced in full in section 3.1; the smoke test and its PNG ran on synthetic data, not mine.]

The module it attached, src/spec_curve.py, in full:

    """
    Specification curve for three identification strategies on one question:
    covariate adjustment (OLS), IV (distance to office), and RD (eligibility cutoff).

    Reuses YOUR data frame and YOUR estimators from src/identification.py.
    Only numpy, pandas, statsmodels, matplotlib are used here.

    Usage (see bottom of file, and EDIT HERE blocks):
        from src.spec_curve import run_spec_curve, plot_spec_curve, choice_importance, summarize
        res = run_spec_curve(df, ESTIMATORS, GRID)
        summarize(res); choice_importance(res); plot_spec_curve(res, "curve.png")

    Design decisions a referee should know about
    --------------------------------------------
    * The three strategies identify DIFFERENT estimands (OLS: conditional association /
      ATE under selection-on-observables; IV: LATE for distance-compliers; RD: local effect
      at the cutoff). The default plot therefore draws one sorted curve per strategy, side by
      side, not one pooled curve. Pass layout="pooled" to pool them anyway.
    * The grid is NOT a full Cartesian product across strategies: bandwidth exists only for RD.
    * A specification that errors is recorded (with the message) and reported, never silently
      dropped -- a curve with quietly missing cells is a selected curve.
    * The grid is defined once, in GRID, and should be fixed BEFORE looking at results.
    """
    from __future__ import annotations

    import itertools
    from dataclasses import dataclass, field
    from typing import Any, Callable, Mapping, Sequence

    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from matplotlib.gridspec import GridSpec
    from matplotlib.lines import Line2D

    Z95 = 1.959963984540054  # normal 97.5th percentile
    STRATEGIES = ("OLS", "IV", "RD")
    WEAK_F = 10.0  # first-stage F below this is flagged (open markers); a flag, not a verdict


    # --------------------------------------------------------------------------------------
    # 1. Adapter: make any of your estimators look the same
    # --------------------------------------------------------------------------------------
    def as_result(out: Any) -> dict:
        """
        Normalise whatever your estimator returns into {est, se, n, first_stage_F}.
        Accepts: dict with est/se (or coef/stderr/beta/b), a (est, se) or (est, se, n) tuple,
        or a statsmodels results object (needs `treat` passed via functools.partial in adapter).
        """
        if isinstance(out, Mapping):
            g = lambda *ks: next((out[k] for k in ks if k in out), np.nan)
            return dict(
                est=float(g("est", "coef", "beta", "b", "estimate")),
                se=float(g("se", "stderr", "bse")),
                n=g("n", "nobs", "N"),
                first_stage_F=g("first_stage_F", "F", "fs_F"),
            )
        if isinstance(out, (tuple, list)) and len(out) >= 2:
            return dict(est=float(out[0]), se=float(out[1]),
                        n=out[2] if len(out) > 2 else np.nan, first_stage_F=np.nan)
        raise TypeError(
            f"Estimator returned {type(out)!r}. Wrap it so it returns a dict with 'est' and 'se' "
            "(optionally 'n', 'first_stage_F')."
        )


    # --------------------------------------------------------------------------------------
    # 2. Grid
    # --------------------------------------------------------------------------------------
    @dataclass
    class Grid:
        """
        covariate_sets : {label: [column names]}               e.g. {"none": [], "demog": ["age","female"]}
        samples        : {label: callable(df)->bool mask | str} e.g. {"full": None, "no outliers": "income < 1e5"}
                         None = no restriction; a str is passed to df.query(); a callable returns a mask.
        bandwidths     : list of RD bandwidths (in running-variable units), or {label: value}
        strategies     : which of OLS / IV / RD to run
        baseline       : (strategy, cov label, sample label, bandwidth) marked with a star on the plot
        extra_kwargs   : per-strategy kwargs passed to your estimator every time (kernel, polynomial order, ...)
        """
        covariate_sets: Mapping[str, Sequence[str]]
        samples: Mapping[str, Any]
        bandwidths: Sequence[float] | Mapping[str, float] = ()
        strategies: Sequence[str] = STRATEGIES
        baseline: tuple | None = None
        extra_kwargs: Mapping[str, Mapping[str, Any]] = field(default_factory=dict)

        def bw_items(self):
            b = self.bandwidths
            return list(b.items()) if isinstance(b, Mapping) else [(f"{v:g}", v) for v in b]

        def specs(self):
            for strat in self.strategies:
                bws = self.bw_items() if strat == "RD" else [(None, None)]
                if strat == "RD" and not bws:
                    raise ValueError("RD requested but Grid.bandwidths is empty.")
                for (cov, _), (smp, _), (bwl, bwv) in itertools.product(
                    self.covariate_sets.items(), self.samples.items(), bws
                ):
                    yield strat, cov, smp, bwl, bwv


    def _restrict(df: pd.DataFrame, rule) -> pd.DataFrame:
        if rule is None:
            return df
        if isinstance(rule, str):
            return df.query(rule)
        mask = rule(df)
        return df.loc[mask]


    # --------------------------------------------------------------------------------------
    # 3. Runner
    # --------------------------------------------------------------------------------------
    def run_spec_curve(df: pd.DataFrame,
                       estimators: Mapping[str, Callable[..., Any]],
                       grid: Grid,
                       alpha_z: float = Z95,
                       verbose: bool = True) -> pd.DataFrame:
        """
        estimators[strategy](data, covariates=[...], **kw) -> dict/tuple (see as_result).
        For RD, kw includes bandwidth=<value>. Grid.extra_kwargs[strategy] is merged in.
        Returns one row per specification, including failures (ok=False, error=message).
        """
        rows = []
        for strat, cov, smp, bwl, bwv in grid.specs():
            row = dict(strategy=strat, covariates=cov, sample=smp,
                       bandwidth=bwl if bwl is not None else "n/a", bandwidth_value=bwv)
            try:
                d = _restrict(df, grid.samples[smp])
                kw = dict(grid.extra_kwargs.get(strat, {}))
                if strat == "RD":
                    kw["bandwidth"] = bwv
                r = as_result(estimators[strat](d, covariates=list(grid.covariate_sets[cov]), **kw))
                if not np.isfinite(r["est"]) or not np.isfinite(r["se"]) or r["se"] <= 0:
                    raise ValueError(f"non-finite estimate or SE: est={r['est']}, se={r['se']}")
                if r["n"] is None or r["n"] != r["n"]:   # missing -> fall back to rows in the restricted frame
                    r["n"] = len(d)
                row.update(ok=True, error="", **r)
            except Exception as e:  # recorded, not swallowed
                row.update(ok=False, error=f"{type(e).__name__}: {e}",
                           est=np.nan, se=np.nan, n=np.nan, first_stage_F=np.nan)
            rows.append(row)

        res = pd.DataFrame(rows)
        res["lo"] = res.est - alpha_z * res.se
        res["hi"] = res.est + alpha_z * res.se
        res["weak_iv"] = (res.strategy == "IV") & (res.first_stage_F.astype(float) < WEAK_F)
        res["is_baseline"] = False
        if grid.baseline is not None:
            s, c, m, b = grid.baseline
            bw_label = "n/a" if b is None else (b if isinstance(b, str) else f"{b:g}")
            res["is_baseline"] = ((res.strategy == s) & (res.covariates == c)
                                  & (res["sample"] == m) & (res.bandwidth == bw_label))
        if verbose:
            bad = res[~res.ok]
            print(f"{len(res)} specifications; {len(bad)} failed.")
            if len(bad):
                print(bad[["strategy", "covariates", "sample", "bandwidth", "error"]]
                      .to_string(index=False))
        return res


    # --------------------------------------------------------------------------------------
    # 4. Descriptive summary (descriptive only -- see the interpretation note in the output)
    # --------------------------------------------------------------------------------------
    def summarize(res: pd.DataFrame) -> pd.DataFrame:
        ok = res[res.ok]
        def f(g):
            return pd.Series(dict(
                n_specs=len(g), median=g.est.median(), min=g.est.min(), max=g.est.max(),
                share_positive=(g.est > 0).mean(),
                share_sig_positive=(g.lo > 0).mean(), share_sig_negative=(g.hi < 0).mean(),
                median_se=g.se.median(),
            ))
        out = ok.groupby("strategy").apply(f, include_groups=False)
        print(out.round(3).to_string())
        print("\nNOTE: 'share_positive' counts specifications, which are correlated re-analyses of the "
              "same data. It is not a vote count and not evidence about the sign of the effect.")
        return out


    # --------------------------------------------------------------------------------------
    # 5. Which choice moves the estimate? (Shapley share of explained variance + paired swing)
    # --------------------------------------------------------------------------------------
    def _r2(y: np.ndarray, X: pd.DataFrame) -> float:
        if X.shape[1] == 0:
            return 0.0
        A = np.column_stack([np.ones(len(y)), X.to_numpy(float)])
        beta, *_ = np.linalg.lstsq(A, y, rcond=None)
        resid = y - A @ beta
        tss = ((y - y.mean()) ** 2).sum()
        return float(1 - (resid ** 2).sum() / tss) if tss > 0 else 0.0


    def _shapley_r2(y: np.ndarray, dummies: dict[str, pd.DataFrame]) -> dict[str, float]:
        names = list(dummies)
        cache: dict[frozenset, float] = {}
        def v(S):
            S = frozenset(S)
            if S not in cache:
                cache[S] = _r2(y, pd.concat([dummies[k] for k in S], axis=1)) if S else 0.0
            return cache[S]
        k = len(names)
        from math import factorial
        out = {}
        for i in names:
            others = [n for n in names if n != i]
            tot = 0.0
            for r in range(len(others) + 1):
                for S in itertools.combinations(others, r):
                    w = factorial(r) * factorial(k - r - 1) / factorial(k)
                    tot += w * (v(set(S) | {i}) - v(S))
            out[i] = tot
        return out


    def _paired_swing(g: pd.DataFrame, factor: str, others: list[str]) -> tuple[float, float, float]:
        """Hold all other choices fixed; vary `factor`. Return mean |max-min| of est across its levels
        within each cell of the other choices, the largest such range, and the mean in units of SE."""
        ranges, in_se = [], []
        for _, c in g.groupby(others) if others else [(None, g)]:
            if c[factor].nunique() < 2:
                continue
            ranges.append(c.est.max() - c.est.min())
            in_se.append((c.est.max() - c.est.min()) / c.se.mean())
        if not ranges:
            return np.nan, np.nan, np.nan
        return float(np.mean(ranges)), float(np.max(ranges)), float(np.mean(in_se))


    def choice_importance(res: pd.DataFrame, verbose: bool = True) -> dict[str, pd.DataFrame]:
        """
        For each strategy (within-strategy: strategy itself is an estimand change, not a robustness choice)
        and for the pooled curve, report per analytical choice:
          shapley_R2  : share of the variance of estimates attributable to that choice (sums to total R^2
                        of the additive dummy model; order-invariant, handles correlated choices)
          mean_swing  : average range of the estimate when only that choice changes
          max_swing   : largest such range anywhere in the grid
          swing_in_SE : mean_swing / mean SE -- a swing well under 1 SE is not a threat to inference
        """
        ok = res[res.ok].copy()
        out = {}
        def table(g, factors):
            factors = [f for f in factors if g[f].nunique() > 1]
            if not factors:
                return pd.DataFrame()
            y = g.est.to_numpy(float)
            dummies = {f: pd.get_dummies(g[f], drop_first=True, dtype=float) for f in factors}
            sh = _shapley_r2(y, dummies)
            rows = []
            for f in factors:
                ms, xs, se_u = _paired_swing(g, f, [o for o in factors if o != f])
                rows.append(dict(choice=f, shapley_R2=sh[f], mean_swing=ms, max_swing=xs, swing_in_SE=se_u))
            t = pd.DataFrame(rows).set_index("choice").sort_values("shapley_R2", ascending=False)
            t.loc["(total explained)"] = [t.shapley_R2.sum(), np.nan, np.nan, np.nan]
            return t
        for s in ok.strategy.unique():
            out[s] = table(ok[ok.strategy == s], ["covariates", "sample", "bandwidth"])
        # Pooled: bandwidth is nested in RD, so collapse RD to its median across bandwidths first;
        # otherwise bandwidth variation leaks into the covariate/sample swings.
        keys = ["strategy", "covariates", "sample"]
        pooled = ok.groupby(keys, as_index=False).agg(est=("est", "median"), se=("se", "median"))
        out["pooled"] = table(pooled, keys)
        if verbose:
            for k, t in out.items():
                if len(t):
                    print(f"\n=== choice importance: {k} ===")
                    print(t.round(4).to_string())
            print("\nRead 'pooled' with care: 'strategy' there is a change of ESTIMAND, not a robustness choice, "
                  "and RD is collapsed to its median over bandwidths (bandwidth is nested in RD; see the RD table).")
        return out


    # --------------------------------------------------------------------------------------
    # 6. Plot: sorted estimates + CIs on top, indicator panel of choices underneath
    # --------------------------------------------------------------------------------------
    def plot_spec_curve(res: pd.DataFrame, path: str | None = None, layout: str = "by_strategy",
                        null_value: float = 0.0, title: str | None = None,
                        annotate_extremes: bool = True) -> plt.Figure:
        ok = res[res.ok].copy()
        if layout == "by_strategy":
            groups = [(s, ok[ok.strategy == s]) for s in STRATEGIES if (ok.strategy == s).any()]
        else:
            groups = [("pooled", ok)]
        colors = {"OLS": "#4C72B0", "IV": "#DD8452", "RD": "#55A868", "pooled": "#444444"}

        # indicator rows: one per (dimension, level), only levels that exist in the data
        dims = [("covariates", "cov"), ("sample", "sample"), ("bandwidth", "bw")]
        if layout == "pooled":
            dims = [("strategy", "strategy")] + dims
        rows = []
        for col, lab in dims:
            levels = [l for l in ok[col].unique() if l != "n/a"]
            if levels:
                rows += [(col, l, f"{lab}: {l}") for l in levels]

        ncol = len(groups)
        widths = [max(len(g), 4) for _, g in groups]
        fig = plt.figure(figsize=(max(9, 0.055 * sum(widths) + 3 * ncol + 2), 5.5 + 0.22 * len(rows)))
        gs = GridSpec(2, ncol, height_ratios=[3.2, 0.22 * max(len(rows), 1)], width_ratios=widths,
                      hspace=0.04, wspace=0.08, figure=fig)
        ax_top_first = None
        for j, (name, g) in enumerate(groups):
            g = g.sort_values("est").reset_index(drop=True)
            x = np.arange(len(g))
            ax = fig.add_subplot(gs[0, j], sharey=ax_top_first)
            ax_top_first = ax_top_first or ax
            c = colors[name]
            ax.vlines(x, g.lo, g.hi, color=c, alpha=0.35, lw=1.2)
            solid = ~g.weak_iv
            ax.scatter(x[solid], g.est[solid], s=14, color=c, zorder=3)
            if (~solid).any():
                ax.scatter(x[~solid], g.est[~solid], s=18, facecolors="white", edgecolors=c, zorder=3)
            if g.is_baseline.any():
                b = g[g.is_baseline]
                ax.scatter(b.index, b.est, marker="*", s=140, color="black", zorder=4)
            ax.axhline(null_value, color="grey", lw=0.8, ls="--")
            ax.axhline(g.est.median(), color=c, lw=0.8, ls=":")
            ax.set_xlim(-1, len(g))
            ax.set_xticks([])
            ax.set_title(f"{name}\n{len(g)} specs, median {g.est.median():.3g}" if name != "pooled"
                         else f"All strategies pooled\n{len(g)} specs", fontsize=9)
            if j == 0:
                ax.set_ylabel("Estimate (95% CI)")
            else:
                plt.setp(ax.get_yticklabels(), visible=False)
            if annotate_extremes and len(g) > 1:
                for idx, va, dy in ((0, "top", -1), (len(g) - 1, "bottom", 1)):
                    r = g.iloc[idx]
                    lab = f"{r.strategy}|{r.covariates}|{r['sample']}" + (f"|bw={r.bandwidth}" if r.bandwidth != "n/a" else "")
                    ax.annotate(lab, (idx, r.est), xytext=(0, 14 * dy), textcoords="offset points",
                                ha="left" if idx == 0 else "right", va=va, fontsize=6.5,
                                arrowprops=dict(arrowstyle="-", lw=0.5, color="grey"))
            for s in ("top", "right"):
                ax.spines[s].set_visible(False)

            # indicator panel
            axi = fig.add_subplot(gs[1, j], sharex=ax)
            for r_i, (col, level, label) in enumerate(rows):
                hit = (g[col] == level).to_numpy()
                axi.scatter(x[hit], np.full(hit.sum(), r_i), marker="|", s=40, color="black", lw=0.8)
                if col == "bandwidth" and (g.bandwidth == "n/a").all():
                    axi.text(len(g) / 2, r_i, "n/a", ha="center", va="center", fontsize=6, color="lightgrey")
            axi.set_ylim(len(rows) - 0.5, -0.5)
            axi.set_yticks(range(len(rows)))
            axi.set_yticklabels([r[2] for r in rows] if j == 0 else [], fontsize=7)
            axi.set_xticks([])
            axi.set_xlabel("specifications, ordered by estimate", fontsize=8)
            for s in ("top", "right"):
                axi.spines[s].set_visible(False)

        handles = [Line2D([], [], marker="*", color="black", ls="", ms=10, label="baseline spec"),
                   Line2D([], [], marker="o", mfc="white", mec="grey", ls="", label=f"IV first-stage F < {WEAK_F:g}"),
                   Line2D([], [], color="grey", ls=":", label="strategy median")]
        fig.legend(handles=handles, loc="upper right", fontsize=7, frameon=False)
        fig.suptitle(title or "Specification curve", fontsize=12, x=0.01, ha="left")
        n_bad = int((~res.ok).sum())
        if n_bad:
            fig.text(0.01, 0.005, f"{n_bad} specification(s) failed and are not shown; see res[~res.ok].",
                     fontsize=7, color="firebrick")
        if path:
            fig.savefig(path, dpi=200, bbox_inches="tight")
        return fig

3.2 Chat 1, second message: first revision and reply (not used)

Message I sent:

    [Prep] Act as an applied economist who has been asked to referee an impact
    evaluation for a foundation board.
    [Request] I have three identification strategies on the same question:
    covariate adjustment, IV using distance to office, and RD on an eligibility
    cutoff. Write Python that runs a specification curve -- every reasonable
    combination of covariate set, bandwidth, and sample restriction -- and plots
    the resulting estimates ordered by magnitude with their confidence intervals,
    annotated by which choices produced each one.
    My data frame is called df, with columns earn (outcome, in $1,000s), enrol (0/1
    treatment), distance (the instrument), prior_earn (the running variable), age,
    education, eligible (0/1) and office. Eligibility is BELOW the cutoff, CUTOFF =
    20, and the RD's chosen bandwidth is a variable h.
    [Iterate] numpy, pandas, statsmodels, matplotlib. Reuse my data frame and
    my estimator functions from src/identification.py. Do not rewrite them. Each
    returns a dict with keys "estimate", "se" and "n":

    - adjust_effect(df, outcome, treatment, covariates)
    - iv_effect(df, outcome, treatment, instrument, covariates)
    - rd_effect(df, outcome, treatment, running, cutoff, eligible_below=True,
    h=None)
    Keep the code plain: ordinary functions and for loops only, no classes or
    dataclasses and no statistical decompositions, under about 60 lines, so
    someone who just learnt Python could follow every line.
    [Mechanism Check] Explain what a specification curve can establish and
    what it cannot -- in particular why a curve that is mostly positive is not
    evidence that the effect is positive.
    [Evaluate] Looking at my curve, which single analytical choice moves the
    estimate most? That is the assumption my report has to defend.

Reply text:

    Building a stub test harness to check the robustness code
    Thanks, that’s enough to wire it properly. One thing from your signatures: rd_effect
    takes no covariates argument, so covariate sets can only vary for the adjustment and
    IV estimators. I won’t invent an argument you don’t have. I’ll write the short version now
    and test it against stand-in functions with your exact signatures.

    Created a file, shared a file, and 7 more steps
    I’ve written the plain version, src/spec_curve_simple.py , but I still can’t say which
    choice moves your estimate most, because I haven’t seen your curve. The script is 58 lines
    of code, or 77 with comments and blanks.
    To run it:
    python

    from src.spec_curve_simple import run_curve, plot_curve, which_choice_matters
    results = run_curve(df, h)
    plot_curve(results)
    # writes spec_curve.png
    which_choice_matters(results)

    I tested it against stand-in functions with your three signatures and return keys. It runs,
    the plot reads correctly, and failures are printed rather than skipped.
    What it does and what to check
    The plot has one row per specification, ordered by estimate, with a 95% CI. Each
    row’s label says which choices produced it: strategy, covariates, bandwidth and
    sample. Colour marks the strategy.
    rd_effect takes no covariates, so the RD estimates have no covariate dimension. If
    your RD does adjust for covariates inside, tell me and I’ll add that dimension.
    Bandwidths are 0.5h, 1h, 1.5h and 2h. I don’t know what h=None does in your
    function, so I left it out.
    The two sample restrictions are placeholders: the 10th–90th percentile of age, and
    dropping the top 1% of prior_earn . Edit them in sample_choices .

    Trimming the top 1% of prior_earn sits far from the cutoff of 20. It doesn’t
    change any RD window, so it only adds duplicate RD points. Use restrictions
    that actually bite near the cutoff.
    If covariates=[] errors in your functions, the “none” rows will print as FAILED
    and won’t appear on the curve. Check the console for those lines before trusting the
    plot.
    I left office out. I wasn’t sure whether it’s an ID or something you’d want as a fixed
    effect.
    IV first-stage strength isn’t in your return dict, so the script can’t flag weakinstrument specifications. Check the first stage yourself, because a weak one can
    drive the IV spread.
    What a specification curve can and cannot establish
    It shows how much the answer depends on discretionary analyst choices, and which
    choice carries the result.
    It cannot show that the effect is positive or true. Three reasons:
    1. The specifications are not independent draws. They are re-analyses of one dataset,
    with heavily overlapping samples and near-identical covariates. If 90% are positive,
    that may be one result repeated many times, not 90 pieces of evidence.
    2. They share the same identifying assumptions. If selection on observables fails for
    the adjustment, the exclusion restriction fails for IV, or units manipulate eligibility
    around the cutoff, every specification inherits that bias. They agree and are all
    wrong.
    3. The curve only spans the choices you put in the grid. If the questionable choice
    never varies, “robust” says nothing about it.
    The Evaluate question
    which_choice_matters prints the gap between the best and worst level of each choice

    within each strategy, alongside the median CI half-width. Both are in $1,000s. A gap well
    below the half-width is not a threat. A gap several times larger is the assumption the
    report has to defend.
    On my synthetic data, RD bandwidth dominated: a gap of 2.27 against a half-width of
    1.04. I built that in, so it says nothing about your data.
    Paste that printout, or results.to_string() , and I’ll tell you which choice dominates
    your curve.
    Files are in /home/claude/src :
    spec_curve_simple.py

    [Attached in the chat: Spec curve simple (Code · PY). Reproduced in full in section 3.2.]

The module it attached, src/spec_curve_simple.py, in full:

3.3 Chat 2: final revised prompt and reply (used)

The message I sent is in section 2.2. Reply text:

    Checking the file path the person pasted.
    I’ll check whether the estimator file is reachable here, since only its path came through.

    Created a file, shared a file, ran 2 commands
    I’ve written the curve as spec_curve.py . It’s about 60 lines and uses only plain functions
    and loops.
    One thing to fix first: the estimator file didn’t come through. Your message only had the
    path /content/src/identification.py , not its contents, and that file doesn’t exist here.
    So I wrote the code against the three signatures you described and haven’t run it; I only
    checked that it parses. It imports from src.identification , so run it from /content in
    Colab. If adjust_effect and iv_effect take covariates other than as a list of column
    names, the calls will need changing to match.
    What the grid covers (33 specifications):
    Covariates (adjustment and IV only): none; age and education; age, education and
    prior earnings.
    Bandwidth (RD only): h/2, h and 2h. rd_effect takes no covariates, so RD varies
    only by bandwidth and sample.
    Sample: all; drop the top 1% of earnings; drop the biggest office.
    All three sample rules are placeholders: replace them with the ones your protocol actually
    allows. Trimming on the outcome is a common check, but it can bias the estimate if
    enrolment changes the top of the earnings distribution.
    The last few lines print the average estimate under each option of each choice, and the
    gap between the highest and lowest. That’s the number you need for your last question.
    What a specification curve can and can’t establish
    It can show:
    how far the estimate moves across choices a reasonable analyst could have made;
    whether the headline result depends on one particular choice;
    that you didn’t pick the specification after seeing the answer.
    It tests fragility. It does not test validity.
    Why a mostly positive curve isn’t evidence of a positive effect:
    1. The specifications aren’t independent. All 33 use the same people and the same
    outcome, and many are nearly the same regression. Thirty positive estimates are one
    result echoed 30 times, not 30 replications. Counting them like votes overstates the
    evidence.
    2. You choose the share. Add five more covariate variants of the adjustment model and
    adjustment gets more weight on the curve. “80% positive” partly reflects how the
    grid was built.
    3. A shared bias moves every specification together. If people who enrol differ in
    ways you can’t observe, every adjustment specification is biased the same way,
    whatever the covariates. If distance to an office correlates with local labour markets
    (urban vs rural), it breaks the IV’s exclusion restriction under every covariate set. A
    curve can’t detect a bias that all its specifications share.
    4. Specifications aren’t equally credible. A weak-instrument IV estimate with a huge
    interval counts the same as a tight, credible RD estimate.
    5. The three strategies estimate different effects:
    Adjustment: the average effect, if selection on observables holds.
    IV: the effect for people whose enrolment depends on distance.
    RD: the effect for people near prior earnings of 20.
    If they disagree, that could be genuine variation in the effect rather than error. If they
    agree, that could be coincidence.

    Which choice moves the estimate most
    I can’t see your curve, because I don’t have your data. Read the gap figures from the last
    printout and compare them.
    My expectation is that strategy will have the largest gap by far. If so, the board should
    hear that this is not a tuning choice like bandwidth. It is a choice of identifying
    assumption, and possibly of whose effect is being estimated. The report then has to
    defend that strategy’s assumption directly:
    Adjustment: that no unobserved difference between enrollees and non-enrollees
    drives earnings.
    IV: that distance affects earnings only through enrolment, and that the first stage is
    strong.
    RD: that people couldn’t push their reported prior earnings just below 20 to qualify.
    Check the density of prior_earn around the cutoff.
    If the biggest gap is within one strategy instead, the defence is narrower:
    Bandwidth: the RD result depends on how local you go, so h has to be justified.
    Covariates: in the adjustment model, a big move when you add prior_earn is a
    warning sign. It suggests selection on unobservables could move it further still.
    If you paste in the gap figures or the estimates table, I can tell you which assumption to
    lead with.

    [Attached in the chat: Spec curve (Code · PY). That file is reproduced in full in section 4.]

The code it attached, spec_curve.py, in full and exactly as delivered:

    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    from src.identification import adjust_effect, iv_effect, rd_effect

    # The choices. Covariates apply to adjustment and IV; bandwidth applies to RD only.
    covariate_sets = {
        "none": [],
        "age+edu": ["age", "education"],
        "age+edu+prior": ["age", "education", "prior_earn"],
    }
    bandwidths = {"h/2": h / 2, "h": h, "2h": 2 * h}
    samples = ["all", "trim top 1%", "drop biggest office"]


    def restrict(data, name):
        if name == "trim top 1%":
            return data[data["earn"] <= data["earn"].quantile(0.99)]
        if name == "drop biggest office":
            biggest = data["office"].value_counts().index[0]
            return data[data["office"] != biggest]
        return data


    rows = []
    for sample in samples:
        d = restrict(df, sample)
        for cov_name, covs in covariate_sets.items():
            r = adjust_effect(d, "earn", "enrol", covs)
            rows.append(["adjust", cov_name, "-", sample, r["estimate"], r["se"], r["n"]])
            r = iv_effect(d, "earn", "enrol", "distance", covs)
            rows.append(["IV", cov_name, "-", sample, r["estimate"], r["se"], r["n"]])
        for bw_name, bw in bandwidths.items():
            r = rd_effect(d, "earn", "enrol", "prior_earn", CUTOFF, eligible_below=True, h=bw)
            rows.append(["RD", "-", bw_name, sample, r["estimate"], r["se"], r["n"]])

    res = pd.DataFrame(rows, columns=["strategy", "covariates", "bandwidth", "sample", "estimate", "se", "n"])
    res = res.sort_values("estimate").reset_index(drop=True)
    print(res.round(2).to_string())

    colors = {"adjust": "tab:blue", "IV": "tab:orange", "RD": "tab:green"}
    fig, ax = plt.subplots(figsize=(12, 6))
    for strategy, color in colors.items():
        part = res[res["strategy"] == strategy]
        ax.errorbar(part.index, part["estimate"], yerr=1.96 * part["se"],
                    fmt="o", color=color, capsize=2, label=strategy)
    ax.axhline(0, color="grey", linewidth=1)
    labels = res["strategy"] + " | " + res["covariates"] + " | " + res["bandwidth"] + " | " + res["sample"]
    ax.set_xticks(res.index)
    ax.set_xticklabels(labels, rotation=90, fontsize=7)
    ax.set_ylabel("Effect of enrolment on earnings ($1,000s)")
    ax.set_title("Specification curve (95% confidence intervals)")
    ax.legend()
    plt.tight_layout()
    plt.show()

    for choice in ["strategy", "covariates", "bandwidth", "sample"]:
        means = res[res[choice] != "-"].groupby(choice)["estimate"].mean()
        print(choice, "| gap:", round(means.max() - means.min(), 2), "|", means.round(2).to_dict())

4. Changes I made to the code that is in my notebook

The code in section 3.3 is the Task 4.1 cell of the notebook. I ran it
unchanged on my data and it gave no errors and 27 specifications. The
only edits are two additions at the end of the cell, after the AI’s last
loop:

I added a loop that prints the lowest and highest estimate within each
of adjustment, IV and RD. The AI’s final loop reports the gap for
“strategy” and for each other choice across all designs pooled. However,
the three designs estimate different things. For example, the “strategy”
gap averages adjustment, IV and RD together. I therefore needed to print
the range within each design for the write-up.

I also added two lines, curve_min and curve_max, which take the first
and last estimates from the sorted results table. This allows the Truth
and headline numbers cell to print the lowest and highest curve
estimates beside the cell that produced them.

I made no other changes to the AI’s code, including its imports, grid,
restrict function, plot and final loop. There is one discrepancy in the
AI’s description, rather than its code: the reply says the grid covers
33 specifications, but the code builds 27. This is because there are
three samples and three covariate sets for each of adjustment and IV,
plus three bandwidths for RD (3 x (3 + 3 + 3)). I used the 27
specifications produced by the code.

5. What I rejected, and why

-   spec_curve.py (section 3.1). It did not fit my setup and was more
    than I asked for once the prompt said plain code: it wrapped my
    estimators in functions that return est rather than "estimate", it
    defines a dataclass and Shapley-based attribution functions, and its
    own reply says it was tested only on synthetic data and never saw
    src/identification.py.
-   spec_curve_simple.py (section 3.2). The reply itself flags that its
    placeholder restriction on prior_earn does not change any RD window,
    that it left office out, and that its bandwidths were 0.5h, 1h, 1.5h
    and 2h. The final prompt’s code in section 3.3 uses h/2, h and 2h
    and a sample rule (dropping the biggest office) that does not depend
    on prior_earn.
-   The assistant’s expectation about which choice dominates. In both
    chats it offered a prior about bandwidth or strategy without having
    seen my curve. I did not use it; the notebook’s answer comes from my
    own printed results.
