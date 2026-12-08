# Python Recreation of the Power BI Sales Performance Dashboard

This script recreates the entire Power BI dashboard logic and visual style in pure Python using Plotly.

## What it does
- Applies the same Power Query transformations (date parsing, Year/Month, Ship Days, Profit Margin %)
- Computes all DAX measures (Total Sales, Profit, Margin %, Order Count, Average Discount, AOV, etc.)
- Generates Power BI-style dashboard pages:
  1. **Executive Overview** — KPI cards + trend + category + segment + region
  2. **Profitability Deep Dive** — Sub-category profit, discount scatter, top products
  3. **AI Visuals** — Key Influencers (feature importance), Anomaly Detection, Forecasting, Smart Narrative

## How to generate the screenshots
```bash
# Place superstore_dataset.csv in data/ or update the path in the script
python python/powerbi_dashboard.py
```
Screenshots are saved to `docs/screenshots/`.

## Power BI Color Palette Used
- Primary Blue: `#118DFF`
- Teal: `#01B8AA`
- Orange: `#E66C37`
- Purple: `#6B007B`
- Green / Red for profit / loss

The generated images are designed to closely match the look and feel of a native Power BI report (clean cards, Segoe UI-style fonts, white background, consistent spacing).