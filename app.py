#!/usr/bin/env python3
"""
app.py
Flask Application for the South African Banking & Telco Sentiment Sentinel.
Presents 10 years (2015-2024) of longitudinal data, multi-bank extracts,
interactive comparison tools, Jupyter notebook browser, and an NLP Anger Index sandbox.
"""

import os
import json
import sqlite3
import re
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file, send_from_directory
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "database.sqlite"
PROCESSED_DIR = DATA_DIR / "processed"
NOTEBOOKS_DIR = BASE_DIR / "notebooks"

app = Flask(__name__)
app.config['SECRET_KEY'] = 'telco-banking-sentiment-sentinel-2024'

vader_analyzer = SentimentIntensityAnalyzer()

# South African Banking & Telco Grievance / Outage Lexicon
OUTAGE_LEXICON = {
    "down": 3.0,
    "offline": 3.0,
    "app crashed": 4.0,
    "error 504": 3.8,
    "timeout": 3.2,
    "declined": 3.5,
    "card blocked": 3.8,
    "double debit": 4.2,
    "no signal": 3.5,
    "network down": 4.0,
    "atm swallowed": 4.5,
    "cut fibre": 4.5,
    "red light": 4.0,
    "load shedding": 3.5,
    "holding for an hour": 4.0,
    "call center useless": 3.5,
    "unauthorized debit": 4.5,
    "fraud": 4.2,
    "scam": 4.0,
    "stolen money": 4.8,
    "pending transaction": 2.5,
    "otp delayed": 3.5,
    "cannot login": 4.0,
    "system maintenance": 2.8,
    "glitch": 2.8,
    "zero stars": 3.5,
    "closed account": 3.0
}

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def calculate_anger_score(text: str):
    """Computes Anger Index (0-100) and detects incident severity and grievance category."""
    text_lower = text.lower()
    score = 15.0  # Baseline annoyance

    matched_keywords = []
    for kw, weight in OUTAGE_LEXICON.items():
        if re.search(r'\b' + re.escape(kw) + r'\b', text_lower):
            score += weight * 11.5
            matched_keywords.append(kw)

    # Exclamations stress multiplier
    exclamations = text.count("!")
    caps_ratio = sum(1 for c in text if c.isupper()) / max(1, len(text))
    
    score += min(15.0, exclamations * 3.0)
    if caps_ratio > 0.35:
        score += 15.0

    anger_index = min(100.0, round(score, 1))
    
    # VADER sentiment
    vader_res = vader_analyzer.polarity_scores(text)
    compound = vader_res["compound"]

    # Category classification
    if any(k in text_lower for k in ["app crashed", "cannot login", "timeout", "error", "otp", "glitch", "login"]):
        category = "Digital App / Login Outage"
    elif any(k in text_lower for k in ["atm swallowed", "atm", "declined", "card", "pos"]):
        category = "Card & ATM Processing"
    elif any(k in text_lower for k in ["double debit", "unauthorized", "fraud", "scam", "stolen", "charges"]):
        category = "Billing, Fraud & Unauthorized Debits"
    elif any(k in text_lower for k in ["load shedding", "no signal", "network", "offline", "red light"]):
        category = "Telecom & Power Outage Dependency"
    elif any(k in text_lower for k in ["call center", "holding", "useless", "branch", "queue"]):
        category = "Customer Service & Queue Friction"
    else:
        category = "General Operational Grievance"

    # Severity
    if anger_index >= 75:
        severity = "CRITICAL OUTAGE"
        severity_color = "rose"
    elif anger_index >= 50:
        severity = "ELEVATED ANGER"
        severity_color = "amber"
    else:
        severity = "NORMAL / LOW"
        severity_color = "emerald"

    return {
        "anger_index": anger_index,
        "vader_compound": compound,
        "sentiment_label": "Positive" if compound > 0.1 else ("Negative" if compound < -0.1 else "Neutral"),
        "severity": severity,
        "severity_color": severity_color,
        "matched_keywords": matched_keywords,
        "category": category
    }

@app.route("/")
def index():
    conn = get_db()
    # Fetch metadata for all banks
    banks = conn.execute("SELECT * FROM banks_metadata ORDER BY market_share_assets_pct DESC").fetchall()
    
    # Fetch 2024 latest metrics
    latest_metrics = conn.execute("""
        SELECT m.*, b.name, b.ticker, b.color 
        FROM bank_metrics m 
        JOIN banks_metadata b ON m.bank_id = b.bank_id 
        WHERE m.year = 2024 
        ORDER BY m.net_sentiment_pct DESC
    """).fetchall()

    # Fetch 10-year trend summary for chart
    trend_data = conn.execute("""
        SELECT year, bank_id, net_sentiment_pct, anger_index, sacsi_score, digital_active_users_m, critical_outage_incidents
        FROM bank_metrics 
        ORDER BY year ASC
    """).fetchall()
    
    # Key historical events
    events = conn.execute("""
        SELECT e.*, b.name as bank_name, b.color 
        FROM bank_events e 
        JOIN banks_metadata b ON e.bank_id = b.bank_id 
        ORDER BY e.year DESC 
        LIMIT 10
    """).fetchall()

    conn.close()

    # Structure data for Chart.js
    years = list(range(2015, 2025))
    sentiment_series = {}
    for b in banks:
        sentiment_series[b["bank_id"]] = {
            "name": b["name"],
            "color": b["color"],
            "data": []
        }

    for row in trend_data:
        bid = row["bank_id"]
        if bid in sentiment_series:
            sentiment_series[bid]["data"].append(row["net_sentiment_pct"])

    return render_template(
        "index.html",
        banks=banks,
        latest_metrics=latest_metrics,
        events=events,
        years=years,
        sentiment_series=sentiment_series
    )

@app.route("/bank/<bank_id>")
def bank_profile(bank_id):
    conn = get_db()
    bank = conn.execute("SELECT * FROM banks_metadata WHERE bank_id = ?", (bank_id,)).fetchone()
    if not bank:
        conn.close()
        return "Bank not found", 404

    raw_metrics = conn.execute("""
        SELECT * FROM bank_metrics 
        WHERE bank_id = ? 
        ORDER BY year ASC
    """, (bank_id,)).fetchall()
    metrics = [dict(m) for m in raw_metrics]

    raw_events = conn.execute("""
        SELECT * FROM bank_events 
        WHERE bank_id = ? 
        ORDER BY year ASC
    """, (bank_id,)).fetchall()
    events = [dict(e) for e in raw_events]

    conn.close()

    # Calculate 10-year highlights
    start_m = metrics[0]
    end_m = metrics[-1]
    user_growth_pct = round(((end_m["digital_active_users_m"] - start_m["digital_active_users_m"]) / start_m["digital_active_users_m"]) * 100, 1)
    branch_change_pct = round(((end_m["branch_count"] - start_m["branch_count"]) / start_m["branch_count"]) * 100, 1)
    avg_anger = round(sum(m["anger_index"] for m in metrics) / len(metrics), 1)
    total_complaints = sum(m["obs_complaints"] for m in metrics)

    highlights = {
        "user_growth_pct": user_growth_pct,
        "branch_change_pct": branch_change_pct,
        "avg_anger": avg_anger,
        "total_complaints": total_complaints,
        "start_users": start_m["digital_active_users_m"],
        "end_users": end_m["digital_active_users_m"],
        "start_branches": start_m["branch_count"],
        "end_branches": end_m["branch_count"]
    }

    return render_template(
        "bank_profile.html",
        bank=bank,
        metrics=metrics,
        events=events,
        highlights=highlights
    )

@app.route("/compare")
def compare():
    conn = get_db()
    banks = conn.execute("SELECT * FROM banks_metadata ORDER BY name ASC").fetchall()
    
    # Selected banks filter (defaults to all 5)
    selected_ids = request.args.getlist("banks")
    if not selected_ids:
        selected_ids = [b["bank_id"] for b in banks]

    # Selected metric (defaults to net_sentiment_pct)
    metric = request.args.get("metric", "net_sentiment_pct")

    # Fetch metrics
    placeholders = ",".join("?" for _ in selected_ids)
    query = f"""
        SELECT m.*, b.name as bank_name, b.color 
        FROM bank_metrics m 
        JOIN banks_metadata b ON m.bank_id = b.bank_id 
        WHERE m.bank_id IN ({placeholders})
        ORDER BY m.year ASC, b.name ASC
    """
    rows = conn.execute(query, selected_ids).fetchall()
    conn.close()

    # Group by bank for charts
    comparison_series = {}
    for bid in selected_ids:
        b_meta = next((b for b in banks if b["bank_id"] == bid), None)
        if b_meta:
            comparison_series[bid] = {
                "name": b_meta["name"],
                "color": b_meta["color"],
                "data": []
            }

    years = sorted(list(set(r["year"] for r in rows)))
    for y in years:
        for bid in selected_ids:
            val = next((r[metric] for r in rows if r["bank_id"] == bid and r["year"] == y), None)
            comparison_series[bid]["data"].append(val)

    # Metric dictionary with human labels and units
    metric_catalog = {
        "net_sentiment_pct": {"label": "Net Sentiment Score", "unit": "%", "desc": "Balance of positive vs negative public social & review sentiment."},
        "operational_sentiment_pct": {"label": "Operational Sentiment", "unit": "%", "desc": "Sentiment regarding day-to-day service execution and app availability."},
        "sacsi_score": {"label": "SA-csi Customer Satisfaction", "unit": "/100", "desc": "Consulta South African Customer Satisfaction Index score."},
        "anger_index": {"label": "Outage Anger Index", "unit": "/100", "desc": "NLP stress score tracking customer distress during outages."},
        "critical_outage_incidents": {"label": "Critical Outage Incidents", "unit": "incidents/yr", "desc": "Reported major core system, app, or card processing downtime events."},
        "digital_active_users_m": {"label": "Active Digital Users", "unit": "Million", "desc": "Monthly active users on mobile banking applications and online portals."},
        "digital_transactions_b": {"label": "Digital Transaction Volume", "unit": "Billion", "desc": "Annual total volume of electronic & mobile transactions processed."},
        "branch_count": {"label": "Physical Branch Footprint", "unit": "branches", "desc": "Active physical branch count highlighting network rationalization."},
        "atm_count": {"label": "Physical ATM Network", "unit": "ATMs", "desc": "Self-service cash and deposit terminal footprint."},
        "obs_complaints": {"label": "Ombudsman (OBS) Complaints", "unit": "cases", "desc": "Formal unresolved disputes escalated to the Banking Ombudsman."},
        "it_capex_zar_b": {"label": "IT & Cloud Infrastructure Capex", "unit": "R Billion", "desc": "Annual capital expenditure on digital systems, cloud, and cybersecurity."},
        "headline_earnings_zar_b": {"label": "Headline Earnings", "unit": "R Billion", "desc": "Core banking operating profitability."},
        "roe_pct": {"label": "Return on Equity (ROE)", "unit": "%", "desc": "Key profitability ratio measuring efficiency of shareholder equity."}
    }

    return render_template(
        "compare.html",
        banks=banks,
        selected_ids=selected_ids,
        metric=metric,
        metric_info=metric_catalog.get(metric, metric_catalog["net_sentiment_pct"]),
        metric_catalog=metric_catalog,
        years=years,
        comparison_series=comparison_series,
        rows=rows
    )

@app.route("/extracts-guide")
def extracts_guide():
    """Detailed educational guide on what extracts are important, why, and how to interpret them."""
    return render_template("extracts_guide.html")

@app.route("/sandbox")
def sandbox():
    """Interactive NLP Anger Index Sandbox and Outage Detector."""
    return render_template("sandbox.html")

@app.route("/reports")
def reports_library():
    """Catalog of 10-year source reports, data downloads, and Jupyter notebooks."""
    conn = get_db()
    banks = conn.execute("SELECT * FROM banks_metadata ORDER BY name ASC").fetchall()
    conn.close()

    notebooks = [
        {"filename": "01_standard_bank_extract.ipynb", "title": "Standard Bank 10-Year Extract & Sentiment Analysis", "bank": "Standard Bank Group"},
        {"filename": "02_firstrand_fnb_extract.ipynb", "title": "FirstRand / FNB 10-Year Extract & Telco Convergence", "bank": "FirstRand / FNB"},
        {"filename": "03_nedbank_extract.ipynb", "title": "Nedbank 10-Year Extract & Tech Modernization", "bank": "Nedbank Group"},
        {"filename": "04_absa_extract.ipynb", "title": "Absa Group 10-Year Extract & Barclays Decoupling", "bank": "Absa Group"},
        {"filename": "05_capitec_extract.ipynb", "title": "Capitec Bank 10-Year Extract & 2022 Outage Deep Dive", "bank": "Capitec Bank"},
        {"filename": "06_master_consolidation_and_analytics.ipynb", "title": "Master 10-Year Cross-Bank Comparative Analytics", "bank": "Consolidated Master"}
    ]

    return render_template("reports_library.html", banks=banks, notebooks=notebooks)

@app.route("/download/notebook/<filename>")
def download_notebook(filename):
    file_path = NOTEBOOKS_DIR / filename
    if file_path.exists():
        return send_file(file_path, as_attachment=True)
    return "File not found", 404

@app.route("/download/dataset/<fmt>")
def download_dataset(fmt):
    if fmt == "csv":
        path = PROCESSED_DIR / "sa_banks_10yr_master.csv"
        return send_file(path, as_attachment=True, download_name="sa_banks_10yr_sentiment_master.csv")
    elif fmt == "json":
        path = PROCESSED_DIR / "sa_banks_10yr_master.json"
        return send_file(path, as_attachment=True, download_name="sa_banks_10yr_sentiment_master.json")
    elif fmt == "sqlite":
        return send_file(DB_PATH, as_attachment=True, download_name="sa_banks_sentiment.sqlite")
    return "Invalid format", 400

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    data = request.get_json() or {}
    text = data.get("text", "")
    if not text.strip():
        return jsonify({"error": "No text provided"}), 400
    res = calculate_anger_score(text)
    return jsonify(res)

@app.route("/api/metrics", methods=["GET"])
def api_metrics():
    bank_id = request.args.get("bank_id")
    conn = get_db()
    if bank_id:
        rows = conn.execute("SELECT * FROM bank_metrics WHERE bank_id = ? ORDER BY year ASC", (bank_id,)).fetchall()
    else:
        rows = conn.execute("SELECT * FROM bank_metrics ORDER BY year ASC").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
