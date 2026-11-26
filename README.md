# Helping New Farmers Access Credit: A Nova Scotia Jurisdictional Scan

**Jurisdictional scan · Briefing note · Options analysis · Data analysis**

A Government of Nova Scotia-style briefing note that compares how Nova Scotia, five other provinces and the federal government help new and young farmers get credit. It then recommends options for the Province.

➡️ **Read the briefing note:** [`briefing-note/Briefing_Note_Farm_Credit_Jurisdictional_Scan.md`](briefing-note/Briefing_Note_Farm_Credit_Jurisdictional_Scan.md)

![Instrument matrix](figures/01_instrument_matrix.png)

## Why this topic

Nova Scotia has the **oldest farm operators in Canada** (average age 58.2 in 2021), and only 8.1% of farms report a succession plan. Getting credit is one of the biggest barriers for the next generation.

The project also builds on my own experience. I worked for 12+ years in the Central Bank of Nigeria's Development Finance Department, including on the **Agricultural Credit Guarantee Scheme Fund** (see my companion repo, [acgsf-incentive-policy-analysis](https://github.com/dexterfire23-cpu/acgsf-incentive-policy-analysis)). This scan applies those lessons on guarantee design to a Canadian provincial setting.

## Key findings

| # | Finding |
|---|---|
| 1 | Nova Scotia has the broadest toolkit in the scan: direct lending, interest rebates (up to $100k) and a new land-access pilot. **All three rely on provincial capital.** |
| 2 | The **Farm Loan Board's portfolio grew 38% in two years**, to about **82% of its $275M regulatory limit** (March 2023). |
| 3 | **New Brunswick, Quebec and Manitoba use loan guarantees** to bring private lenders' capital into farm lending. This scan found no Nova Scotia provincial farm loan guarantee. |
| 4 | Manitoba indexes its young-farmer rebate to interest rates, and Quebec publishes a **14-day service standard** for guarantee decisions. Both are design features Nova Scotia could adopt. |

**Recommendation:** publish service standards and outcome reporting now, and develop a costed pilot guarantee on new-entrant loans from credit unions and banks. Interest-rate indexing should be assessed in the Plant Your Roots evaluation.

## Repository structure

```
├── briefing-note/
│   └── Briefing_Note_Farm_Credit_Jurisdictional_Scan.md   # Issue, background, scan, options, recommendation
├── data/
│   ├── program_scan.csv        # 11 programs, 7 jurisdictions, instrument flags, key terms, source URL
│   ├── instrument_matrix.csv   # Jurisdiction × instrument summary (generated)
│   ├── nsflb_portfolio.csv     # Farm Loan Board portfolio from NS Public Accounts
│   └── ns_farm_context.csv     # Census of Agriculture 2021 indicators
├── figures/                    # Charts used in the briefing note
├── src/
│   └── build_scan.py           # Builds the matrix and charts from the data
└── docs/
    ├── METHOD.md               # Scan scope, criteria and limitations
    └── SOURCES.md              # Full source list
```

## Reproduce

```bash
pip install -r requirements.txt
python src/build_scan.py
```

## Skills demonstrated

Jurisdictional scans · Government of Nova Scotia briefing-note format · Policy options analysis · Program design (loan guarantees, interest rebates) · Public-accounts analysis · Equity considerations (African Nova Scotian, Mi'kmaq and newcomer farmers) · Python (pandas, matplotlib)

---

*Independent portfolio analysis. Not a Government of Nova Scotia document.*

**Mfon Azebeokhai** · Dartmouth, Nova Scotia · mfonazebeokhai@gmail.com
