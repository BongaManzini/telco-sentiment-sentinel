# Telco Sentiment Sentinel

**Discipline:** AI & Data Science

An NLP sentiment monitor and Outage Anger Index built to track South African ISP and banking infrastructure disruptions across social media and 10 years of public reporting (2015–2024). It pairs a real-time outage sentiment analyzer with a Flask dashboard comparing how South Africa's five major banks—Standard Bank, FirstRand/FNB, Nedbank, Absa, and Capitec—handle load shedding, cellular tower battery depletion, core system cutovers, and MVNO convergence.

Live demo: https://bongamanzini.github.io/telco-sentiment-sentinel/

## What it does

- **Outage Anger Index (0–100):** Scores text for outage-related frustration around Stage 6 load shedding, tower battery loss, and payment gateway timeouts.
- **10-Year Sentiment & Operations Dashboard:** Compares Net, Operational, and Reputational Sentiment against digital adoption, branch rationalization, and IT spend across all five banks from 2015 to 2024.
- **Multi-Bank Comparison:** Compares institutions side by side on operational resilience, sentiment elasticity, digital efficiency, and regulatory dispute volume.
- **Reproducible Extraction Notebooks:** Six Jupyter notebooks extract per-bank metrics and export consolidated CSV, JSON, and SQLite (`data/database.sqlite`) datasets, covering Standard Bank's Finacle overhaul, AWS/Azure migration, and 2019 closure of 104 branches; FNB Connect and eBucks; Nedbank's R10bn Managed Evolution replatforming and Avo super-app; Absa's 2018–2019 Barclays separation cutovers; and Capitec's growth from 6M to 22M customers, Capitec Connect MVNO, and August 2022 48-hour outage.

## Data sources

- **Integrated Annual Reports & Annual Financial Statements (2015–2024):** Active digital/mobile app users, electronic transaction volumes, branch and ATM network changes, IT/cloud capex, headline earnings, and ROE.
- **BrandsEye / DataEQ South African Banking Sentiment Index:** Annual Net, Operational, and Reputational Sentiment (%) across 2.5M+ public mentions per year.
- **Consulta SA-csi:** South African Customer Satisfaction Index scores (out of 100) and perceived value metrics.
- **Ombudsman for Banking Services (OBS / NFO) Annual Reports:** Statutory dispute volumes, ATM/fraud complaint breakdowns, and percentage of rulings in favor of customers.

## Stack

- **Backend & NLP:** Python, Flask (`app.py`, `telco_sentiment_analyzer.py`), SQLite
- **Data & Notebooks:** Jupyter Notebooks, CSV/JSON
- **Frontend:** HTML, Jinja2 templates, Chart.js, Lucide icons (`index.html` for the static live demo)

## Running locally

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Build the datasets and SQLite database, regenerate the notebooks if needed, and run the test suite:

```bash
python3 scripts/build_data.py
python3 scripts/generate_notebooks.py
python3 scripts/test_app.py
```

Start the Flask server:

```bash
python3 app.py
```

Open `http://localhost:5000` in your browser, or open `index.html` directly for the static frontend.
