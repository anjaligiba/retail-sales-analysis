# Retail Sales Data Analysis — Beginner Self-Study Project

*Self-study project | 2025*

My first hands-on data analysis project, built to learn the fundamentals of
working with data in Python — loading, cleaning, exploring, and visualising a
retail sales dataset. This project gave me the foundations in pandas, data
cleaning, and reporting that I later built on in my **2026 Data Quality &
Governance Framework**.

---

## What I Set Out to Learn

- How to load and explore a dataset with **pandas**
- How to handle **missing values** and clean data
- How to **group, aggregate, and pivot** data to find insights
- How to **visualise** findings clearly with matplotlib

---

## The Dataset

A simulated retail sales dataset for 2024 — sales across 5 product categories,
4 regions, and 12 months (with a few missing values to practise cleaning).

| Column | Description |
|--------|-------------|
| month | Sales month |
| category | Product category |
| region | Sales region |
| sales_eur | Sales value in EUR |
| units_sold | Units sold (some missing) |

---

## What I Did

1. **Loaded and inspected** the data, checking structure and missing values.
2. **Cleaned** the data — filled missing `units_sold` using the median.
3. **Analysed** sales by category, region, and month to find trends.
4. **Visualised** the results in a 4-panel dashboard.

---

## Key Insights

- **Total annual sales:** ~EUR 686,000
- **Top category:** Electronics (~EUR 247,000)
- **Top region:** East
- **Best month:** November — confirming a clear seasonal (holiday) sales peak

---

## Tech Stack

- **Python** (pandas, numpy)
- **Matplotlib** for visualisation

---

## What I Learned

This project taught me that good analysis starts with **clean, trustworthy data** —
a lesson that directly inspired my next project on data quality and governance.
It also showed me how powerful clear visualisation is for turning numbers into
insights people can actually act on.

---

## Files

| File | Purpose |
|------|---------|
| `sales_analysis.py` | Full analysis script |
| `sales_data.csv` | The dataset |
| `sales_dashboard.png` | Visual dashboard of insights |

*Built by Anjali Balan — Rotterdam, Netherlands*
