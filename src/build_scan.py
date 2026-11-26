"""
Nova Scotia farm credit jurisdictional scan: build figures and summary tables.

Run from the repository root:
    python src/build_scan.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA, FIG = ROOT / "data", ROOT / "figures"
FIG.mkdir(exist_ok=True)

BLUE, INK, INK_2, GRID, EMPTY = "#257de0", "#191919", "#666666", "#e5e5e5", "#d9d9d9"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.edgecolor": GRID, "axes.labelcolor": INK_2,
    "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "xtick.color": INK_2, "ytick.color": INK_2,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "figure.dpi": 150,
})
INSTRUMENTS = {
    "direct_lending": "Direct lending",
    "loan_guarantee": "Loan guarantee",
    "interest_rebate_or_rate_discount": "Interest rebate /\nrate discount",
    "land_access_or_lease": "Land access /\nlease",
}
ORDER = ["Nova Scotia", "New Brunswick", "Prince Edward Island", "Quebec", "Manitoba", "Alberta", "Federal"]


def note(fig, text):
    fig.text(0.01, 0.01, text, fontsize=7.5, color=INK_2)


def instrument_matrix(scan):
    m = scan.groupby("jurisdiction")[list(INSTRUMENTS)].max().reindex(ORDER)
    m.to_csv(DATA / "instrument_matrix.csv")
    fig, ax = plt.subplots(figsize=(8, 4.6))
    for yi, jur in enumerate(m.index):
        for xi, col in enumerate(INSTRUMENTS):
            has = m.loc[jur, col] == 1
            ax.scatter(xi, yi, s=260, color=BLUE if has else "white",
                       edgecolor=BLUE if has else EMPTY, linewidth=1.5, zorder=3)
            ax.text(xi, yi, "✓" if has else "", ha="center", va="center", color="white", fontsize=9, zorder=4)
    ax.set_xticks(range(len(INSTRUMENTS)), INSTRUMENTS.values())
    ax.set_yticks(range(len(m.index)), m.index)
    ax.invert_yaxis()
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xlim(-0.6, len(INSTRUMENTS) - 0.4)
    ax.set_title("Nova Scotia lends and rebates, but has no provincial farm loan guarantee", pad=34)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    note(fig, "Filled = instrument found in this scan (programs current as of November 2026). Source: program websites; see data/program_scan.csv.")
    fig.savefig(FIG / "01_instrument_matrix.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return m


def portfolio_chart(p):
    p = p.copy()
    p["year"] = pd.to_datetime(p.fiscal_year_end).dt.year
    p["loans_m"] = p.loans_receivable_net_cad_thousand / 1000
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.bar(p.year.astype(str), p.loans_m, color=BLUE, width=0.6)
    for x, y in zip(p.year.astype(str), p.loans_m):
        ax.annotate(f"${y:,.0f}M", (x, y), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5, color=INK)
    ax.axhline(275, color=INK_2, linestyle="--", linewidth=1)
    ax.text(-0.4, 279, "Regulatory limit on outstanding principal: $275M (2023)", fontsize=8.5, color=INK_2)
    ax.set_ylim(0, 300)
    ax.set_ylabel("Loans receivable, net ($ millions)")
    ax.set_xlabel("Fiscal year ending March 31")
    share = p.iloc[-1].loans_receivable_net_cad_thousand / p.iloc[-1].regulatory_principal_limit_cad_thousand * 100
    growth = (p.iloc[-1].loans_m / p[p.year == 2021].loans_m.iloc[0] - 1) * 100
    ax.set_title(f"Farm Loan Board portfolio grew {growth:.0f}% in two years, to {share:.0f}% of its limit")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    note(fig, "Source: Nova Scotia Public Accounts, Farm Loan Board financial statements (2014, 2019-2023). 2015-2017 not shown.")
    fig.savefig(FIG / "02_nsflb_portfolio.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return share, growth


def main():
    scan = pd.read_csv(DATA / "program_scan.csv")
    port = pd.read_csv(DATA / "nsflb_portfolio.csv")
    m = instrument_matrix(scan)
    share, growth = portfolio_chart(port)
    print(m.to_string())
    print(f"\nNSFLB portfolio at March 31, 2023: {share:.1f}% of regulatory limit; growth since 2021: {growth:.1f}%")


if __name__ == "__main__":
    main()
