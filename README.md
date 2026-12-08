# Sales Performance Dashboard - Power BI Project

## Overview
This project demonstrates a complete Sales Performance Dashboard built using **Power BI**, **Power Query (M)**, **DAX**, and **Python** for data preparation. The dataset is the classic **Sample Superstore** sales data (approximately 10,000 orders), originally from Tableau/Kaggle, covering 2019–2022 fictional retail transactions.

The dashboard provides KPIs, trends, category analysis, regional performance, customer segments, and profitability insights.

## Dashboard Screenshots

### Executive Overview
![Executive Overview](docs/screenshots/01_Executive_Overview.svg)

### Profitability Deep Dive
![Profitability Deep Dive](docs/screenshots/02_Profitability_Deep_Dive.svg)

### Native AI Visuals
![Native AI Visuals](docs/screenshots/03_AI_Visuals.svg)

### DAX Measures Showcase
![DAX Measures Showcase](docs/screenshots/04_DAX_Measures_Showcase.svg)

### Customer & Shipping Analysis
![Customer & Shipping](docs/screenshots/05_Customer_Shipping.svg)

## Dataset Source
- Original: Superstore Sales Dataset (Kaggle / public Tableau sample)
- Local file: `data/superstore_dataset.csv`
- License: Public domain / commonly used educational dataset

## Project Structure
```
├── data/
│   └── superstore_dataset.csv
├── python/
│   └── data_prep.py
├── powerbi/
│   ├── PowerQuery_Steps.md
│   └── DAX_Measures.md
├── docs/
│   ├── Dashboard_Build_Guide.md
│   ├── Native_PowerBI_AI_Visuals.md
│   └── screenshots/
├── README.md
└── LICENSE
```

## Tools Used
- **Python** (pandas, matplotlib, seaborn) – data cleaning, EDA, feature engineering
- **Power Query (M)** – data import, cleaning, calendar table, relationships
- **DAX** – measures for Sales, Profit, Margin, YoY, etc.
- **Power BI Desktop** – data model, visualizations, interactive dashboard

## Quick Start
1. Clone this repository
2. Open Power BI Desktop
3. Follow `docs/Dashboard_Build_Guide.md`
4. Import the CSV and apply the Power Query + DAX steps

## Key Features of the Dashboard
- KPI cards, trends, category/segment/region analysis
- Profitability deep dive and customer insights
- Time intelligence (YTD, YoY) and native AI visuals

## Author
Jeevesh Bhatia  
GitHub: [Jeeveshb2003](https://github.com/Jeeveshb2003)

## License
MIT License – see LICENSE file.
