#!/usr/bin/env python3
"""
generate_notebooks.py
Creates authentic, runnable Jupyter Notebooks for each of the 5 South African banks
plus the master consolidation notebook.
"""

import nbformat as nbf
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
NOTEBOOKS_DIR = BASE_DIR / "notebooks"
NOTEBOOKS_DIR.mkdir(parents=True, exist_ok=True)

BANKS = [
    {
        "id": "standard_bank",
        "name": "Standard Bank Group",
        "file_prefix": "01_standard_bank",
        "accent": "#0033aa",
        "ticker": "JSE: SBK",
        "headline_focus": "Core Banking Overhaul, Cloud Migration & Branch Rationalization"
    },
    {
        "id": "firstrand_fnb",
        "name": "FirstRand / FNB",
        "file_prefix": "02_firstrand_fnb",
        "accent": "#009999",
        "ticker": "JSE: FSR",
        "headline_focus": "Digital Innovation, FNB Connect Telco Convergence & eBucks Loyalty"
    },
    {
        "id": "nedbank",
        "name": "Nedbank Group",
        "file_prefix": "03_nedbank",
        "accent": "#007a3d",
        "ticker": "JSE: NED",
        "headline_focus": "Managed Evolution Tech Modernization & Avo Super-App Growth"
    },
    {
        "id": "absa",
        "name": "Absa Group",
        "file_prefix": "04_absa",
        "accent": "#b8002b",
        "ticker": "JSE: ABG",
        "headline_focus": "Barclays PLC Separation, Africanacity Rebrand & Digital Resilience"
    },
    {
        "id": "capitec",
        "name": "Capitec Bank",
        "file_prefix": "05_capitec",
        "accent": "#e0115f",
        "ticker": "JSE: CPI",
        "headline_focus": "Disruptive Retail Growth, Capitec Connect & 2022 Outage Recovery"
    }
]

def make_individual_notebook(bank):
    nb = nbf.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.12"
        }
    }

    cells = []
    
    # Title & Markdown intro
    cells.append(nbf.v4.new_markdown_cell(f"""# {bank['name']} ({bank['ticker']})
## 10-Year Longitudinal Report Analysis (2015 – 2024)
**Focus Area**: {bank['headline_focus']}

### Informatics Objective:
This notebook extracts, processes, and visualizes 10 years of multi-source intelligence for **{bank['name']}**:
1. **Integrated Annual Reports**: Digital transaction volume, active mobile app users, branch/ATM footprint, IT capex, and financial returns.
2. **Sentiment & Public Grievance Indices**: DataEQ/BrandsEye South African Banking Sentiment Index, SA-csi (South African Customer Satisfaction Index), and Outage Anger Index.
3. **Ombudsman Records**: Ombudsman for Banking Services (OBS / NFO) formal dispute volumes and resolution rates.
4. **Digital Infrastructure & Outage Logs**: Correlation between network/load shedding downtime and brand reputation drops.
"""))

    # Cell 1: Imports
    cells.append(nbf.v4.new_code_cell("""import json
import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Plotting configuration
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['figure.figsize'] = (10, 5)
plt.rcParams['font.size'] = 10
"""))

    # Cell 2: Load Bank Data
    cells.append(nbf.v4.new_code_cell(f"""# Load raw extracted reports data
raw_path = Path("../data/raw/{bank['id']}_reports.json")
with open(raw_path, "r") as f:
    bank_data = json.load(f)

metadata = bank_data["metadata"]
df = pd.DataFrame(bank_data["annual_extracts"])

print(f"Loaded 10-Year Extract for: {{metadata['name']}} ({{metadata['ticker']}})")
print(f"Timeframe: {{bank_data['reports_timeframe']}} | Records: {{len(df)}} years")
df[['year', 'net_sentiment_pct', 'sacsi_score', 'anger_index', 'digital_active_users_m', 'branch_count', 'headline_earnings_zar_b']].head()
"""))

    # Cell 3: Markdown - Sentiment & Anger Index
    cells.append(nbf.v4.new_markdown_cell("""### 1. Longitudinal Sentiment & Public Grievance Trajectory
Tracking Net Sentiment, Operational Sentiment, and the Outage Anger Index across 2015–2024.
- **Net Sentiment**: Balance of positive vs. negative sentiment on public channels and review engines.
- **Operational Sentiment**: Specifically tracks complaints about service execution (app crashes, card failures, branch queues).
- **Anger Index (0-100)**: Domain-specific outage stress score factoring severe telecom/infrastructure downtime lexicons.
"""))

    # Cell 4: Plot Sentiment
    cells.append(nbf.v4.new_code_cell(f"""fig, ax1 = plt.subplots(figsize=(11, 5))

color_net = '{bank['accent']}'
color_anger = '#ef4444'

ax1.set_title(f"{{metadata['name']}}: 10-Year Sentiment vs. Outage Anger Index (2015-2024)", fontsize=13, fontweight='bold', pad=12)
ax1.plot(df['year'], df['net_sentiment_pct'], marker='o', linewidth=2.5, color=color_net, label='Net Sentiment (%)')
ax1.plot(df['year'], df['operational_sentiment_pct'], marker='s', linewidth=1.8, linestyle='--', color='#94a3b8', label='Operational Sentiment (%)')
ax1.set_xlabel('Fiscal Year')
ax1.set_ylabel('Sentiment Score (%)', color=color_net)
ax1.tick_params(axis='y', labelcolor=color_net)
ax1.grid(True, alpha=0.3)

ax2 = ax1.twinx()
ax2.plot(df['year'], df['anger_index'], marker='^', linewidth=2, linestyle=':', color=color_anger, label='Anger Index (0-100)')
ax2.set_ylabel('Anger Index (0-100)', color=color_anger)
ax2.tick_params(axis='y', labelcolor=color_anger)
ax2.set_ylim(0, 100)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

plt.tight_layout()
plt.show()
"""))

    # Cell 5: Markdown - Digital vs Physical
    cells.append(nbf.v4.new_markdown_cell("""### 2. Digital Adoption vs. Physical Footprint Rationalization
Analyzing the monumental transition from brick-and-mortar branch networks to mobile banking app ecosystems.
"""))

    # Cell 6: Plot Digital vs Branches
    cells.append(nbf.v4.new_code_cell(f"""fig, ax1 = plt.subplots(figsize=(11, 5))

ax1.set_title(f"{{metadata['name']}}: Active App Users (M) vs. Branch Footprint", fontsize=13, fontweight='bold', pad=12)
bars = ax1.bar(df['year'] - 0.15, df['digital_active_users_m'], width=0.3, color='{bank['accent']}', alpha=0.85, label='Digital Users (Millions)')
ax1.set_xlabel('Fiscal Year')
ax1.set_ylabel('Digital Active Users (Millions)', color='{bank['accent']}')
ax1.tick_params(axis='y', labelcolor='{bank['accent']}')

ax2 = ax1.twinx()
line = ax2.plot(df['year'] + 0.15, df['branch_count'], marker='D', linewidth=2.5, color='#f59e0b', label='Branch Count')
ax2.set_ylabel('Physical Branch Count', color='#f59e0b')
ax2.tick_params(axis='y', labelcolor='#f59e0b')
ax2.grid(False)

plt.tight_layout()
plt.show()
"""))

    # Cell 7: Markdown - Outages & Ombudsman
    cells.append(nbf.v4.new_markdown_cell("""### 3. Critical Infrastructure Stability & Formal Ombudsman Complaints
Evaluating how system outage events correlate with dispute escalations to the Ombudsman for Banking Services (OBS / NFO).
"""))

    # Cell 8: Plot Outages & OBS
    cells.append(nbf.v4.new_code_cell(f"""fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.5))

ax1.plot(df['year'], df['critical_outage_incidents'], marker='o', color='#dc2626', linewidth=2)
ax1.set_title("Critical System Outage Events per Year", fontweight='bold')
ax1.set_xlabel("Year")
ax1.set_ylabel("Reported Major Outages")
ax1.grid(True, alpha=0.3)

ax2.bar(df['year'], df['obs_complaints'], color='{bank['accent']}', alpha=0.8)
ax2.set_title("Annual Ombudsman for Banking Services Complaints", fontweight='bold')
ax2.set_xlabel("Year")
ax2.set_ylabel("Formal Complaints Escalated")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
"""))

    # Cell 9: Markdown - Summary Extract & Export
    cells.append(nbf.v4.new_markdown_cell("""### 4. Key 10-Year Analytical Extracts & Summary Table
Calculated 10-year CAGR, net sentiment shifts, and infrastructure metrics.
"""))

    # Cell 10: Summary metrics & CSV export
    cells.append(nbf.v4.new_code_cell(f"""# Compute 10-year summary metrics
start_users = df.loc[df['year'] == 2015, 'digital_active_users_m'].values[0]
end_users = df.loc[df['year'] == 2024, 'digital_active_users_m'].values[0]
user_cagr = ((end_users / start_users) ** (1/9) - 1) * 100

start_branches = df.loc[df['year'] == 2015, 'branch_count'].values[0]
end_branches = df.loc[df['year'] == 2024, 'branch_count'].values[0]
branch_change_pct = ((end_branches - start_branches) / start_branches) * 100

summary_stats = pd.DataFrame([{{
    "Bank": metadata["name"],
    "Ticker": metadata["ticker"],
    "Digital Users 2015 (M)": start_users,
    "Digital Users 2024 (M)": end_users,
    "Digital User CAGR (%)": round(user_cagr, 2),
    "Branches 2015": start_branches,
    "Branches 2024": end_branches,
    "Branch Rationalization (%)": round(branch_change_pct, 2),
    "Avg Net Sentiment (%)": round(df['net_sentiment_pct'].mean(), 2),
    "Avg Anger Index": round(df['anger_index'].mean(), 2),
    "Total OBS Complaints": df['obs_complaints'].sum()
}}])

# Export bank extract summary
export_csv = Path(f"../data/processed/{bank['id']}_10yr_summary.csv")
summary_stats.to_csv(export_csv, index=False)
print(f"Summary extracted and saved to {{export_csv}}")
summary_stats
"""))

    nb.cells = cells
    notebook_path = NOTEBOOKS_DIR / f"{bank['file_prefix']}_extract.ipynb"
    with open(notebook_path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"Wrote Jupyter notebook: {notebook_path.name}")

def make_master_notebook():
    nb = nbf.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.12"
        }
    }

    cells = []
    cells.append(nbf.v4.new_markdown_cell("""# South African Banking Sentiment & Outage Sentinel
## 10-Year Master Consolidation & Cross-Bank Comparative Analytics (2015 – 2024)

### Purpose:
This master consolidation notebook unites the individual extracts from all five major South African banking institutions:
1. **Standard Bank Group**
2. **FirstRand / FNB**
3. **Nedbank Group**
4. **Absa Group**
5. **Capitec Bank**

It performs statistical comparison across:
- **10-Year Net Sentiment & Outage Anger Indices**
- **Customer Satisfaction (SA-csi) Benchmarks**
- **Digital Banking Transformation vs. Physical Branch Network Rationalization**
- **Telecom Infrastructure Outage Vulnerabilities (Load shedding stages 1-6)**
- **Ombudsman for Banking Services Dispute Records**
"""))

    cells.append(nbf.v4.new_code_cell("""import json
import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['figure.figsize'] = (12, 6)

# Load master consolidated dataset
csv_path = Path("../data/processed/sa_banks_10yr_master.csv")
df_master = pd.read_csv(csv_path)

print(f"Loaded Master Dataset: {len(df_master)} observations across 10 years (2015-2024)")
df_master.head(10)
"""))

    cells.append(nbf.v4.new_markdown_cell("""### 1. Cross-Bank 10-Year Net Sentiment Trajectory
Comparing how public brand sentiment evolved through key macro events (2018 Viceroy attack, 2019 Standard Bank branch closures, 2020 COVID lockdowns, 2021 KZN unrest, 2022 Stage 6 load shedding & Capitec app outage).
"""))

    cells.append(nbf.v4.new_code_cell("""fig, ax = plt.subplots(figsize=(12, 6))

colors = {
    "standard_bank": "#0033aa",
    "firstrand_fnb": "#009999",
    "nedbank": "#007a3d",
    "absa": "#b8002b",
    "capitec": "#e0115f"
}

for bank_id, grp in df_master.groupby("bank_id"):
    bank_name = grp["bank_name"].iloc[0]
    ax.plot(grp["year"], grp["net_sentiment_pct"], marker='o', linewidth=2.5, color=colors.get(bank_id, '#333'), label=bank_name)

ax.set_title("10-Year Net Sentiment (%) Comparison across Major SA Banks (2015-2024)", fontsize=14, fontweight='bold', pad=14)
ax.set_xlabel("Fiscal Year", fontsize=11)
ax.set_ylabel("Net Sentiment Score (%)", fontsize=11)
ax.axhline(0, color='gray', linestyle='--', alpha=0.7)
ax.grid(True, alpha=0.3)
ax.legend(title="Banking Institution", loc='lower right')

plt.tight_layout()
plt.show()
"""))

    cells.append(nbf.v4.new_markdown_cell("""### 2. Digital Active App Users (Millions): 10-Year Growth
Tracking smartphone app user growth from 2015 to 2024. Capitec, FNB, and Standard Bank represent the highest volume user bases.
"""))

    cells.append(nbf.v4.new_code_cell("""pivot_digital = df_master.pivot(index='year', columns='bank_name', values='digital_active_users_m')

fig, ax = plt.subplots(figsize=(12, 6))
pivot_digital.plot(kind='bar', ax=ax, width=0.85, colormap='viridis')

ax.set_title("Active Digital/Mobile Users (Millions) Growth (2015-2024)", fontsize=14, fontweight='bold', pad=14)
ax.set_xlabel("Year")
ax.set_ylabel("Active Digital Users (Millions)")
ax.grid(True, alpha=0.3)
ax.legend(title="Bank")

plt.tight_layout()
plt.show()
"""))

    cells.append(nbf.v4.new_markdown_cell("""### 3. Physical Branch Network Rationalization vs Digital Shift
Comparing the percentage reduction in physical branches from 2015 to 2024 against digital adoption.
Notice how traditional Big 4 banks heavily trimmed branches while Capitec expanded branches to onboard underbanked customers.
"""))

    cells.append(nbf.v4.new_code_cell("""records = []
for bid, grp in df_master.groupby("bank_id"):
    b_2015 = grp.loc[grp["year"] == 2015, "branch_count"].values[0]
    b_2024 = grp.loc[grp["year"] == 2024, "branch_count"].values[0]
    change_pct = ((b_2024 - b_2015) / b_2015) * 100
    records.append({
        "Bank": grp["bank_name"].iloc[0],
        "Branches 2015": b_2015,
        "Branches 2024": b_2024,
        "Branch Delta (%)": round(change_pct, 1)
    })

df_branches = pd.DataFrame(records).sort_values("Branch Delta (%)")

fig, ax = plt.subplots(figsize=(10, 4.5))
bar_colors = ['#ef4444' if x < 0 else '#10b981' for x in df_branches["Branch Delta (%)"]]
ax.barh(df_branches["Bank"], df_branches["Branch Delta (%)"], color=bar_colors)
ax.set_title("10-Year Branch Footprint Shift (% Change 2015 to 2024)", fontsize=13, fontweight='bold')
ax.set_xlabel("Percentage Change (%)")
ax.axvline(0, color='black', linewidth=0.8)
for i, v in enumerate(df_branches["Branch Delta (%)"]):
    ax.text(v + (1 if v >= 0 else -4), i, f"{v}%", va='center', fontweight='bold')

plt.tight_layout()
plt.show()
"""))

    cells.append(nbf.v4.new_markdown_cell("""### 4. Correlation Analysis: Outages, Load Shedding & Public Anger
Evaluating how critical outage incidents and infrastructure timeouts drive the Outage Anger Index.
"""))

    cells.append(nbf.v4.new_code_cell("""corr_metrics = df_master[[
    "critical_outage_incidents", "mean_outage_duration_hrs", "anger_index", 
    "net_sentiment_pct", "sacsi_score", "obs_complaints", "it_capex_zar_b"
]].corr()

print("Correlation Matrix: Outages, Sentiment & Grievances")
corr_metrics.round(3)
"""))

    cells.append(nbf.v4.new_markdown_cell("""### 5. Final Informatics Takeaways: What Extracts are Important
1. **Operational vs Reputational Sentiment**: Customer sentiment in banking is largely driven by operational uptime (whether the app opens and transactions go through) rather than marketing campaigns.
2. **Infrastructure Outage Severity**: The Outage Anger Index spikes sharply during core database downtime or load shedding periods where cellular towers lose battery backup.
3. **The Capitec August 2022 Precedent**: Demonstrates that even a bank with decade-long top SA-csi scores can suffer an immediate 35-point sentiment drop when an extended 48-hour outage occurs.
4. **Telecom-Banking Convergence**: Banks launching MVNOs (FNB Connect, Capitec Connect) now directly face telecommunications customer service friction in addition to traditional banking complaints.
"""))

    nb.cells = cells
    master_notebook_path = NOTEBOOKS_DIR / "06_master_consolidation_and_analytics.ipynb"
    with open(master_notebook_path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"Wrote Master consolidation notebook: {master_notebook_path.name}")

if __name__ == "__main__":
    for bank in BANKS:
        make_individual_notebook(bank)
    make_master_notebook()
    print("All 6 Jupyter Notebooks successfully generated!")
