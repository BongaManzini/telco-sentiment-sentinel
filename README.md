# South African Banking & Telco Sentiment Sentinel (2015 – 2024)

> **Live Interactive Web Platform**: Flask Multi-Page Analytical Dashboard & Longitudinal Sentiment Monitor  
> **Dataset Scope**: 10 Full Fiscal Years (2015–2024) across South Africa's Big 5 Banks: **Standard Bank, FirstRand / FNB, Nedbank, Absa, and Capitec**

A longitudinal informatics and natural language processing (NLP) intelligence platform tracking customer sentiment, infrastructure outages (load shedding, cellular tower battery depletion, and core banking failures), digital banking adoption, and formal regulatory disputes across the South African financial sector.

---

## 1. Project Architecture & Components

```
Telco-Sentiment-Sentinel/
├── app.py                      # Flask Application Server (routes, APIs, NLP inference)
├── data/                       # Structured Data Repository
│   ├── raw/                    # Raw institutional report extracts (JSON)
│   │   ├── standard_bank_reports.json
│   │   ├── firstrand_fnb_reports.json
│   │   ├── nedbank_reports.json
│   │   ├── absa_reports.json
│   │   └── capitec_reports.json
│   ├── processed/              # Consolidated 10-year datasets
│   │   ├── sa_banks_10yr_master.csv
│   │   └── sa_banks_10yr_master.json
│   └── database.sqlite         # Relational SQLite database
├── notebooks/                  # Individual Extraction & Consolidation Notebooks
│   ├── 01_standard_bank_extract.ipynb
│   ├── 02_firstrand_fnb_extract.ipynb
│   ├── 03_nedbank_extract.ipynb
│   ├── 04_absa_extract.ipynb
│   ├── 05_capitec_extract.ipynb
│   └── 06_master_consolidation_and_analytics.ipynb
├── scripts/                    # Automation & Testing pipelines
│   ├── build_data.py           # Dataset builder & SQLite indexer
│   ├── generate_notebooks.py   # Programmatic Jupyter notebook generator
│   └── test_app.py             # Automated route & API test suite
├── templates/                  # Modern Jinja2 Web UI Templates
│   ├── base.html               # Responsive navigation, Lucide icons, Chart.js
│   ├── index.html              # 10-Year Executive Dashboard & Net Sentiment Leaderboard
│   ├── bank_profile.html       # Individual Bank Deep-Dive with KPI cards & dual charts
│   ├── compare.html            # Multi-Bank Comparison Tool with dynamic selectors
│   ├── extracts_guide.html     # "What Extracts are Important & Ways to Compare" Guide
│   ├── sandbox.html            # Real-Time NLP Outage Anger Index Sandbox
│   └── reports_library.html    # 10-Year Literature & Notebook Download Center
├── requirements.txt            # Python dependencies
└── README.md                   # Documentation
```

---

## 2. The 10-Year Data Sources & Extraction Corpora

Each banking institution has a dedicated extraction notebook drawing from four primary empirical reporting bodies:
1. **Integrated Annual Reports & Annual Financial Statements (2015–2024)**: Active digital/mobile app users, electronic transaction volumes, physical branch rationalization, ATM network changes, IT and cloud capital expenditure, headline earnings, and ROE.
2. **BrandsEye / DataEQ South African Banking Sentiment Index**: Annual Net Sentiment (%), Operational Sentiment (%), and Reputational Sentiment (%) tracking over 2.5 million public mentions per year.
3. **Consulta SA-csi (South African Customer Satisfaction Index)**: Statistically calibrated customer satisfaction scores (out of 100) and perceived value metrics.
4. **Ombudsman for Banking Services (OBS / NFO) Annual Reports**: Formal statutory dispute volumes, ATM/fraud complaint distributions, and percentage of findings ruled in favor of the customer.

---

## 3. Dedicated Jupyter Notebooks

Each bank has an isolated, self-contained notebook extracting its metrics and generating longitudinal plots:
- [`01_standard_bank_extract.ipynb`](file:///home/bongamanzini/Documents/Coding%20Projects/AI-and-Machine-Learning/Telco-Sentiment-Sentinel/notebooks/01_standard_bank_extract.ipynb): Finacle core overhaul, AWS/Azure multi-cloud migration, and the 2019 closure of 104 branches.
- [`02_firstrand_fnb_extract.ipynb`](file:///home/bongamanzini/Documents/Coding%20Projects/AI-and-Machine-Learning/Telco-Sentiment-Sentinel/notebooks/02_firstrand_fnb_extract.ipynb): FNB Connect telco MVNO convergence, eBucks loyalty mechanics, and app revamp sentiment.
- [`03_nedbank_extract.ipynb`](file:///home/bongamanzini/Documents/Coding%20Projects/AI-and-Machine-Learning/Telco-Sentiment-Sentinel/notebooks/03_nedbank_extract.ipynb): R10bn "Managed Evolution" IT replatforming and the Avo super-app ecosystem.
- [`04_absa_extract.ipynb`](file:///home/bongamanzini/Documents/Coding%20Projects/AI-and-Machine-Learning/Telco-Sentiment-Sentinel/notebooks/04_absa_extract.ipynb): Separation from Barclays PLC, system cutover outage spikes (2018–2019), and "Africanacity" rebirth.
- [`05_capitec_extract.ipynb`](file:///home/bongamanzini/Documents/Coding%20Projects/AI-and-Machine-Learning/Telco-Sentiment-Sentinel/notebooks/05_capitec_extract.ipynb): Exponential customer expansion (6M to 22M), Capitec Connect MVNO, and the August 2022 48-hour outage deep dive.
- [`06_master_consolidation_and_analytics.ipynb`](file:///home/bongamanzini/Documents/Coding%20Projects/AI-and-Machine-Learning/Telco-Sentiment-Sentinel/notebooks/06_master_consolidation_and_analytics.ipynb): Consolidated cross-bank comparative analytics, correlation matrices, and database export.

---

## 4. Key Extracts: What Matters & How to Compare

The web platform features an in-depth guide on interpreting banking extracts:
- **Operational vs. Reputational Sentiment ("The Reality Gap")**: Why marketing campaigns don't prevent customer churn when transactional uptime fails.
- **The Outage Anger Index (0–100)**: Modeling customer stress during Stage 6 load shedding, tower battery loss, and payment gateway timeouts.
- **Branch Rationalization Paradox**: How closing branches too quickly without peri-urban digital literacy causes severe customer pushback.
- **Telecom-Banking Convergence**: Analyzing the new risk profile when banks launch cellular networks (MVNOs).
- **The 4-Pillar Evaluation Framework**: Comparing institutions via *Operational Resilience*, *Sentiment Elasticity*, *Digital Efficiency*, and *Regulatory Dispute Hygiene*.

---

## 5. Quick Start & Execution

### Setup Environment
```bash
# Activate virtual environment
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### Build Data & Generate Notebooks
```bash
# Generate raw JSONs, master CSV, and SQLite database
python3 scripts/build_data.py

# Programmatically generate all 6 Jupyter Notebooks
python3 scripts/generate_notebooks.py

# Run test suite
python3 scripts/test_app.py
```

### Launch Flask Web Platform
```bash
# Start Flask server
python3 app.py
```
Open your browser at `http://localhost:5000` to interact with:
- **/**: 10-Year Sentiment Sentinel Overview & 2024 Leaderboard
- **/bank/<bank_id>**: Institutional profiles (e.g., `/bank/standard_bank`, `/bank/capitec`)
- **/compare**: Dynamic Multi-Bank Comparative Analytics Tool
- **/extracts-guide**: "What Extracts are Important & Ways to Compare Each"
- **/sandbox**: Real-Time NLP Grievance & Anger Index Engine
- **/reports**: Open Data Downloads & Notebook Repository

---

## Author

**Bonga Manzini**  
BSc Informatics – University of South Africa (UNISA)  
Portfolio: [https://bongamanzini.github.io/portfolio/](https://bongamanzini.github.io/portfolio/)
