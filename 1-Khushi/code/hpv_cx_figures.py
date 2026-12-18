#!/usr/bin/env python3
"""
Figures for: HPV vaccination and cervical cancer screening among US women
aged 21-49 years, BRFSS 2012-2024.

Reads the results workbook exported from the Stata logs (results.xlsx) and writes
publication figures sized for Cancer Epidemiology, Biomarkers & Prevention
(AACR): double-column width 7 in, sans-serif text 6-9 pt, RGB, white background.

Outputs (in --outdir), each as vector PDF, 600-dpi LZW TIFF and 300-dpi PNG:
  Figure1_adjusted_probabilities   adjusted probability of each screening outcome
                                   by vaccination status, with AMEs
  Figure2_period_AMEs              AME by 2-year survey period, both exposures
  Figure3_subgroup_AMEs            AME of initiation within covariate subgroups
  FigureS1_subgroup_AMEs_completion  same as Figure 3 for series completion
  FigureS2_heterogeneity_pvalues   heatmap of the 100 joint Wald test p values

Usage:
  python hpv_cx_figures.py --results results.xlsx --outdir figures
Requires: pandas, numpy, matplotlib, openpyxl
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap, BoundaryNorm

# --------------------------------------------------------------------------
# Style. Two categorical hues (validated: CVD dE 24.7, normal-vision dE 33.6),
# a neutral gray for the reference group, recessive hairline grid.
# Marker shape is a second channel so figures survive grayscale printing.
# --------------------------------------------------------------------------
BLUE, ORANGE, GRAY = "#2a78d6", "#eb6834", "#8c8b86"
INK, INK2, GRID = "#1a1a19", "#52514e", "#e4e3df"
BLUE_RAMP = ["#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"]

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
    "font.size": 7.5,
    "axes.titlesize": 8,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "legend.fontsize": 7,
    "axes.edgecolor": INK2,
    "axes.labelcolor": INK,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,          # embed TrueType so text stays editable
    "ps.fonttype": 42,
    "savefig.facecolor": "white",
})

OUTCOMES = [
    ("cx_ever", "Ever screened"),
    ("pap_3yr", "Pap test within 3 years"),
    ("hpvt_5yr", "HPV test within 5 years"),
    ("cx_concord", "USPSTF-concordant screening"),
    ("cx_any3yr", "Any screening test within 3 years"),
]
OUTCOME_LABEL = dict(OUTCOMES)
OUTCOME_SHORT = {
    "Ever screened": "Ever\nscreened",
    "Pap test within 3 years": "Pap test\n≤3 y",
    "HPV test within 5 years": "HPV test\n≤5 y",
    "USPSTF-concordant screening": "USPSTF-\nconcordant",
    "Any screening test within 3 years": "Any test\n≤3 y",
}
PERIODS = ["2012", "2013-14", "2015-16", "2017-18", "2019-20", "2021-22", "2023-24"]
PERIOD_LABEL = {p: p.replace("-", "–") for p in PERIODS}

# Covariate modifiers: (sheet label, group-1 level = less advantaged, group-2 level, display)
MODIFIERS = [
    ("Race/ethnicity", "Not NH White", "NH White", "Race and ethnicity", "Other", "Non-Hispanic White"),
    ("Education", "High school or less", "Some college or more", "Education", "High school or less", "Some college or more"),
    ("Household income", "<$50,000", ">=$50,000", "Household income", "<$50,000", "≥$50,000"),
    ("Marital status", "Not married/partnered", "Married/partnered", "Marital status", "Not married or partnered", "Married or partnered"),
    ("Health insurance", "Uninsured", "Insured", "Health insurance", "Uninsured", "Insured"),
    ("Usual source of care", "No", "Yes", "Usual source of care", "None", "Has one"),
    ("Cost barrier to care", "Yes", "No", "Cost barrier to care", "Yes", "No"),
    ("Routine checkup, past year", "No", "Yes", "Routine checkup, past year", "No", "Yes"),
]
BONFERRONI = 0.05 / 100


def save(fig, outdir: Path, name: str):
    outdir.mkdir(parents=True, exist_ok=True)
    fig.savefig(outdir / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(outdir / f"{name}.tiff", dpi=600, bbox_inches="tight",
                pil_kwargs={"compression": "tiff_lzw"})
    fig.savefig(outdir / f"{name}.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def p_str(p: float) -> str:
    """P value text: 4 decimals below 0.001 and near 0.05 (so 0.0495 and 0.0502
    are not both shown as 0.050); otherwise 3 decimals."""
    if p < 0.0001:
        return "<0.0001"
    if p < 0.001 or 0.045 <= p < 0.055:
        return f"{p:.4f}"
    return f"{p:.3f}"


def fmt_p(p: float) -> str:
    s = p_str(p)
    return f"P {s}" if s.startswith("<") else f"P = {s}"


def load(path: Path):
    margins = pd.read_excel(path, sheet_name="Margins_tx")
    ame = pd.read_excel(path, sheet_name="Table2_AME")
    sub = pd.read_excel(path, sheet_name="Subgroups_dydx").dropna(subset=["dydx"])
    joint = pd.read_excel(path, sheet_name="Joint_tests").dropna(subset=["Joint p"])
    for df in (sub,):
        df["dydx_pp"] = df["dydx"] * 100
        df["lower_pp"] = df["dydx_lower"] * 100
        df["upper_pp"] = df["dydx_upper"] * 100
    return margins, ame, sub, joint


# --------------------------------------------------------------------------
# Figure 1: adjusted probabilities (dumbbell) with AME annotation
# --------------------------------------------------------------------------
def figure1(margins, ame, outdir):
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9), sharey=True)
    panels = [("hpv_ever", "Initiated", "Unvaccinated", "Initiated", "A  HPV vaccine initiation (≥1 dose)",
               "Not vaccinated", "Initiated"),
              ("hpv_complete", "Completed", "Not completed", "Completed", "B  HPV vaccine series completion",
               "Not completed", "Completed")]
    y = np.arange(len(OUTCOMES))[::-1]
    for ax, (xvar, expo, lev0, lev1, title, lab0, lab1) in zip(axes, panels):
        for yi, (ovar, olab) in zip(y, OUTCOMES):
            m = margins[(margins["Outcome var"] == ovar) & (margins["Exposure var"] == xvar)]
            r0 = m[m["Exposure level"] == lev0].iloc[0]
            r1 = m[m["Exposure level"] == lev1].iloc[0]
            p0, p1 = r0["Margin"] * 100, r1["Margin"] * 100
            ax.plot([p0, p1], [yi, yi], color=GRID, lw=2.2, zorder=1, solid_capstyle="round")
            ax.errorbar(p0, yi, xerr=[[p0 - r0["Lower"] * 100], [r0["Upper"] * 100 - p0]],
                        fmt="o", ms=5, mfc="white", mec=GRAY, mew=1.4, ecolor=GRAY, elinewidth=1, capsize=0, zorder=3)
            ax.errorbar(p1, yi, xerr=[[p1 - r1["Lower"] * 100], [r1["Upper"] * 100 - p1]],
                        fmt="o", ms=5.5, mfc=BLUE, mec="white", mew=0.8, ecolor=BLUE, elinewidth=1, capsize=0, zorder=4)
            a = ame[(ame["Outcome var"] == ovar) & (ame["Exposure var"] == xvar)].iloc[0]
            ax.text(101, yi, f"+{a['dydx']*100:.1f} ({a['dydx_lower']*100:.1f}–{a['dydx_upper']*100:.1f})",
                    va="center", ha="left", fontsize=6.8, color=INK)
        ax.set_xlim(30, 100)
        ax.set_xticks([30, 40, 50, 60, 70, 80, 90, 100])
        ax.set_xlabel("Adjusted probability, %")
        ax.grid(axis="x", color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.set_title(title, loc="left", fontweight="bold", color=INK, pad=14)
        ax.text(101, y[0] + 0.62, "AME, pp (95% CI)", fontsize=6.6, color=INK2, ha="left", va="bottom")
        ax.tick_params(axis="y", length=0)
        handles = [Line2D([], [], marker="o", ls="", mfc="white", mec=GRAY, mew=1.4, ms=5, label=lab0),
                   Line2D([], [], marker="o", ls="", mfc=BLUE, mec="white", ms=5.5, label=lab1)]
        ax.legend(handles=handles, loc="lower left", frameon=False, handletextpad=0.3, borderaxespad=0.2)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels([o[1] for o in OUTCOMES])
    axes[0].set_ylim(-0.6, len(OUTCOMES) - 0.4)
    fig.subplots_adjust(wspace=0.55)
    save(fig, outdir, "Figure1_adjusted_probabilities")


# --------------------------------------------------------------------------
# Figure 2: AME by survey period, small multiples by outcome
# --------------------------------------------------------------------------
def figure2(sub, joint, outdir):
    per = sub[sub["Subgroup"] == "Survey period"].copy()
    fig, axes = plt.subplots(1, 5, figsize=(7.0, 2.6), sharey=True)
    x = np.arange(len(PERIODS))
    for ax, (ovar, olab) in zip(axes, OUTCOMES):
        ax.axvspan(4.5, 6.5, color="#f1f0ec", lw=0, zorder=0)
        ax.axhline(0, color=INK2, lw=0.6, zorder=1)
        for expo, color, marker, dx in (("Initiated", BLUE, "o", -0.14), ("Completed", ORANGE, "s", 0.14)):
            d = per[(per["Outcome var"] == ovar) & (per["Exposure"] == expo)]
            d = d.set_index("Subgroup level").reindex(PERIODS)
            ok = d["dydx_pp"].notna().values
            xs = x[ok] + dx
            ax.vlines(xs, d["lower_pp"].values[ok], d["upper_pp"].values[ok], color=color, lw=1, zorder=2)
            ax.plot(xs, d["dydx_pp"].values[ok], color=color, lw=0.8, alpha=0.5, zorder=2)
            ax.plot(xs, d["dydx_pp"].values[ok], ls="", marker=marker, ms=4.2, mfc=color, mec="white",
                    mew=0.7, zorder=3)
            p = joint[(joint["Outcome"] == olab) & (joint["Exposure"] == expo)
                      & (joint["Subgroup"] == "Survey period")]["Joint p"].iloc[0]
            yy = 0.98 if expo == "Initiated" else 0.90
            ax.text(0.03, yy, f"{'Init.' if expo == 'Initiated' else 'Compl.'}: {fmt_p(p)}"
                    + ("†" if p < BONFERRONI else ""), transform=ax.transAxes, fontsize=5.8,
                    color=INK2, va="top", ha="left")
        ax.set_xticks(x)
        ax.set_xticklabels([PERIOD_LABEL[p] for p in PERIODS], rotation=90, fontsize=6.3)
        ax.set_title(OUTCOME_SHORT[olab], fontsize=7.3, color=INK, fontweight="bold")
        ax.grid(axis="y", color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.set_xlim(-0.6, 6.6)
    axes[0].set_ylabel("AME, percentage points (95% CI)")
    axes[0].set_ylim(-7, 47)
    axes[0].set_yticks([0, 10, 20, 30, 40])
    axes[2].text(0, 1.5, "n/a", ha="center", va="bottom", fontsize=5.8, color=INK2)
    from matplotlib.patches import Patch
    handles = [Line2D([], [], color=BLUE, marker="o", ms=4.2, mec="white", lw=1, label="HPV vaccine initiation"),
               Line2D([], [], color=ORANGE, marker="s", ms=4.2, mec="white", lw=1, label="Series completion"),
               Patch(color="#f1f0ec", label="Redesigned screening items (2021 onward)")]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.07))
    fig.subplots_adjust(wspace=0.12)
    save(fig, outdir, "Figure2_period_AMEs")


# --------------------------------------------------------------------------
# Figure 3 / S1: subgroup AMEs for covariate modifiers (forest, by outcome)
# --------------------------------------------------------------------------
def subgroup_forest(sub, joint, exposure, outdir, name, panel_title):
    rows = []
    for key, g1, g2, disp, l1, l2 in MODIFIERS:
        rows.append(("header", disp, None, None))
        rows.append(("g1", l1, key, g1))
        rows.append(("g2", l2, key, g2))
    n = len(rows)
    ypos = np.arange(n)[::-1].astype(float)
    fig, axes = plt.subplots(1, 5, figsize=(7.0, 5.4), sharey=True)
    for ax, (ovar, olab) in zip(axes, OUTCOMES):
        d = sub[(sub["Outcome var"] == ovar) & (sub["Exposure"] == exposure)]
        ax.axvline(0, color=INK2, lw=0.6)
        overall = None
        for yi, (kind, lab, key, lev) in zip(ypos, rows):
            if kind == "header":
                ax.axhspan(yi - 0.5, yi + 0.5, color="#f5f4f1", lw=0, zorder=0)
                p = joint[(joint["Outcome"] == olab) & (joint["Exposure"] == exposure)
                          & (joint["Subgroup"] == key_for(lab))]["Joint p"].iloc[0]
                mark = "†" if p < BONFERRONI else ("*" if p < 0.05 else "")
                txt = fmt_p(p) + (f" {mark}" if mark else "")
                ax.text(0.98, yi, txt, transform=ax.get_yaxis_transform(), ha="right", va="center",
                        fontsize=5.6, color=INK if mark else INK2, fontweight="bold" if mark else "normal")
                continue
            r = d[(d["Subgroup"] == key) & (d["Subgroup level"] == lev)]
            if r.empty:
                continue
            r = r.iloc[0]
            color, marker = (ORANGE, "^") if kind == "g1" else (BLUE, "o")
            ax.hlines(yi, r["lower_pp"], r["upper_pp"], color=color, lw=1, zorder=2)
            ax.plot(r["dydx_pp"], yi, marker=marker, ls="", ms=4.3, mfc=color, mec="white", mew=0.6, zorder=3)
        ax.set_title(OUTCOME_SHORT[olab], fontsize=7.3, fontweight="bold", color=INK)
        ax.grid(axis="x", color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        lo = min(-6, np.floor(d[d["Subgroup"].isin([m[0] for m in MODIFIERS])]["lower_pp"].min() / 5) * 5)
        hi = np.ceil(d[d["Subgroup"].isin([m[0] for m in MODIFIERS])]["upper_pp"].max() / 5) * 5 + 4
        ax.set_xlim(lo, hi)
        ax.set_xlabel("AME, pp")
    axes[0].set_yticks(ypos)
    labels = [("  " + lab) if kind != "header" else lab for kind, lab, _, _ in rows]
    axes[0].set_yticklabels(labels)
    for t, (kind, *_rest) in zip(axes[0].get_yticklabels(), rows):
        if kind == "header":
            t.set_fontweight("bold")
            t.set_color(INK)
    axes[0].set_ylim(-0.7, n - 0.3)
    handles = [Line2D([], [], color=ORANGE, marker="^", ms=4.3, mec="white", lw=1, label="First-listed subgroup"),
               Line2D([], [], color=BLUE, marker="o", ms=4.3, mec="white", lw=1, label="Second-listed subgroup")]
    fig.subplots_adjust(wspace=0.14, top=0.9)
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.55, 0.945))
    save(fig, outdir, name)


def key_for(display_label: str) -> str:
    for key, _, _, disp, _, _ in MODIFIERS:
        if disp == display_label:
            return key
    raise KeyError(display_label)


# --------------------------------------------------------------------------
# Figure S2: heatmap of the 100 joint Wald tests
# --------------------------------------------------------------------------
def figure_pvalues(joint, outdir):
    mods = ["Age group", "Survey period"] + [m[0] for m in MODIFIERS]
    mod_disp = ["Age group", "Survey period"] + [m[3] for m in MODIFIERS]
    cols = [(o, e) for _, o in OUTCOMES for e in ("Initiated", "Completed")]
    mat = np.full((len(mods), len(cols)), np.nan)
    for i, m in enumerate(mods):
        for j, (o, e) in enumerate(cols):
            mat[i, j] = joint[(joint["Outcome"] == o) & (joint["Exposure"] == e)
                              & (joint["Subgroup"] == m)]["Joint p"].iloc[0]
    bounds = [0, BONFERRONI, 0.001, 0.01, 0.05, 1.0]
    colors = [BLUE_RAMP[6], BLUE_RAMP[5], BLUE_RAMP[3], BLUE_RAMP[1], "#f3f2ee"]
    cmap = LinearSegmentedColormap.from_list("p", colors, N=len(colors))
    norm = BoundaryNorm(bounds, cmap.N)
    fig, ax = plt.subplots(figsize=(7.0, 3.6))
    ax.imshow(np.clip(mat, 1e-9, 1), cmap=cmap, norm=norm, aspect="auto")
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            p = mat[i, j]
            txt = p_str(p)
            dark = p < 0.001
            ax.text(j, i, txt + ("†" if p < BONFERRONI else ""), ha="center", va="center", fontsize=5.8,
                    color="white" if dark else INK)
    ax.set_xticks(range(len(cols)))
    ax.set_xticklabels([f"{OUTCOME_SHORT[o]}\n{'Init.' if e == 'Initiated' else 'Compl.'}" for o, e in cols],
                       fontsize=6.2)
    ax.set_yticks(range(len(mods)))
    ax.set_yticklabels(mod_disp)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks(np.arange(-0.5, len(cols), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(mods), 1), minor=True)
    ax.grid(which="minor", color="white", lw=1.5)
    ax.tick_params(which="minor", length=0)
    from matplotlib.patches import Patch
    leg = [Patch(color=colors[0], label="P < 0.0005 (Bonferroni)"), Patch(color=colors[1], label="0.0005–<0.001"),
           Patch(color=colors[2], label="0.001–<0.01"), Patch(color=colors[3], label="0.01–<0.05"),
           Patch(facecolor=colors[4], edgecolor=GRID, label="≥0.05")]
    ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.5, -0.03), ncol=5, frameon=False, fontsize=6.3)
    save(fig, outdir, "FigureS2_heterogeneity_pvalues")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", default="results.xlsx", type=Path)
    ap.add_argument("--outdir", default="figures", type=Path)
    a = ap.parse_args()
    margins, ame, sub, joint = load(a.results)
    figure1(margins, ame, a.outdir)
    figure2(sub, joint, a.outdir)
    subgroup_forest(sub, joint, "Initiated", a.outdir, "Figure3_subgroup_AMEs",
                    "AME of HPV vaccine initiation within subgroups")
    subgroup_forest(sub, joint, "Completed", a.outdir, "FigureS1_subgroup_AMEs_completion",
                    "AME of HPV vaccine series completion within subgroups")
    figure_pvalues(joint, a.outdir)
    print(f"Figures written to {a.outdir.resolve()}")


if __name__ == "__main__":
    main()
