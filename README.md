# Sales Performance Dashboard - Power BI Project

## Overview
This project demonstrates a complete Sales Performance Dashboard built using **Power BI**, **Power Query (M)**, and **DAX**. The dataset is the classic **Sample Superstore** sales data (approximately 10,000 orders), originally from Tableau/Kaggle, covering 2019–2022 fictional retail transactions.

The dashboard provides KPIs, trends, category analysis, regional performance, customer segments, and profitability insights.

## Dataset Source
- Original: Superstore Sales Dataset (Kaggle / public Tableau sample)
- Local file: `data/superstore_dataset.csv`
- License: Public domain / commonly used educational dataset

## Project Structure
```
├── data/
│   └── superstore_dataset.csv
├── scripts/
│   └── data_prep.py          # Optional Python script for data cleaning & EDA
├── powerbi/
│   ├── PowerQuery_Steps.md
│   └── DAX_Measures.md
├── docs/
│   ├── Dashboard_Build_Guide.md
│   └── Native_PowerBI_AI_Visuals.md
├── README.md
└── LICENSE
```

## Tools Used
- **Power Query (M)** – data import, cleaning, calendar table, relationships
- **DAX** – measures for Sales, Profit, Margin, YoY, etc.
- **Power BI Desktop** – data model, visualizations, interactive dashboard
- **Python** (optional) – data preparation script

## Quick Start
1. Clone this repository
2. Open Power BI Desktop
3. Follow the instructions in `docs/Dashboard_Build_Guide.md`
4. Import `data/superstore_dataset.csv`
5. Apply the Power Query steps and DAX measures

## Key Features of the Dashboard
- KPI cards: Total Sales, Total Profit, Profit Margin %, Order Count
- Monthly / Yearly sales trend
- Sales by Category, Segment, and Region
- Profitability analysis and top products/customers
- Time intelligence (YTD, YoY) and native AI visuals

## Author
Jeevesh Bhatia  
GitHub: [Jeeveshb2003](https://github.com/Jeeveshb2003)

## License
MIT License – see LICENSE file.
