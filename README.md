# Sales Performance Dashboard - Power BI Project

## Overview
This project demonstrates a complete Sales Performance Dashboard built using **Power BI**, **Power Query (M)**, **DAX**, and **Python** for data preparation. The dataset is the classic **Sample Superstore** sales data (approximately 10,000 orders), originally from Tableau/Kaggle, covering 2019–2022 fictional retail transactions.

The dashboard provides KPIs, trends, category analysis, regional performance, customer segments, and profitability insights.

**New**: A full Python recreation of the Power BI dashboard (including KPI cards, Power Query logic, DAX measures, and AI visuals) is available. See `docs/Python_Recreation.md` and `python/powerbi_dashboard.py`.

## Dataset Source
- Original: Superstore Sales Dataset (Kaggle / public Tableau sample)
- Local file: `data/superstore_dataset.csv`
- License: Public domain / commonly used educational dataset

## Project Structure
```
├── data/
│   └── superstore_dataset.csv          # Cleaned dataset
├── python/
│   ├── data_prep.py                    # Python script for data exploration & cleaning
│   └── powerbi_dashboard.py             # Full Power BI-style dashboard recreation in Python
├── powerbi/
│   ├── PowerQuery_Steps.md             # Power Query M code & transformation steps
│   └── DAX_Measures.md                 # Key DAX measures for the model
├── docs/
│   ├── Dashboard_Build_Guide.md        # Step-by-step guide to build the dashboard in Power BI Desktop
│   ├── Native_PowerBI_AI_Visuals.md    # Guide to native AI visuals you can enable
│   └── Python_Recreation.md            # Python recreation details & screenshot generation
├── README.md                           # This file
└── LICENSE
```

## Tools Used
- **Python** (pandas, matplotlib, seaborn, plotly, scikit-learn) – data cleaning, EDA, feature engineering, and full dashboard recreation
- **Power Query (M)** – data import, cleaning, calendar table, relationships
- **DAX** – measures for Sales, Profit, Margin, YoY, etc.
- **Power BI Desktop** – data model, visualizations, interactive dashboard

## Quick Start
1. Clone this repository:
   ```bash
   git clone https://github.com/Jeeveshb2003/Sales-Performance-Dashboard-PowerBI.git
   ```
2. Open Power BI Desktop.
3. Follow the detailed instructions in `docs/Dashboard_Build_Guide.md`.
4. Import `data/superstore_dataset.csv`.
5. Apply Power Query steps from `powerbi/PowerQuery_Steps.md`.
6. Add DAX measures from `powerbi/DAX_Measures.md`.
7. Build the visuals as described.
8. Optionally enable native AI visuals — see `docs/Native_PowerBI_AI_Visuals.md`.

## Python Recreation
Run `python python/powerbi_dashboard.py` (after placing the CSV in `data/`) to generate Power BI-style screenshot images of the dashboard pages, including KPI cards, trends, profitability analysis, and AI visuals approximations.

## Key Features of the Dashboard
- KPI cards: Total Sales, Total Profit, Profit Margin %, Order Count
- Monthly / Yearly sales trend line chart
- Sales & Profit by Category / Sub-Category (bar & treemap)
- Regional map or bar chart
- Segment breakdown (Consumer, Corporate, Home Office)
- Discount impact on profit (scatter)
- Top customers / products
- Slicers for Region, Segment, Category, Year
- YoY comparison and growth %
- Native AI visuals (Key Influencers, Decomposition Tree, Forecasting, Anomaly Detection, Q&A, Smart Narrative)

## Author
Jeevesh Bhatia  
GitHub: [Jeeveshb2003](https://github.com/Jeeveshb2003)

## License
MIT License – see LICENSE file.
