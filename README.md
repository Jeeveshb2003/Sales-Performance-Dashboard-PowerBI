# Sales Performance Dashboard - Power BI Project

## Overview
This project demonstrates a complete Sales Performance Dashboard built using **Power BI**, **Power Query (M)**, **DAX**, and **Python** for data preparation. The dataset is the classic **Sample Superstore** sales data (approximately 10,000 orders), originally from Tableau/Kaggle, covering 2019–2022 fictional retail transactions.

The dashboard provides KPIs, trends, category analysis, regional performance, customer segments, and profitability insights.

## Dashboard Screenshots

### Executive Overview
![Executive Overview](docs/screenshots/01_Executive_Overview.png)

### Profitability Deep Dive
![Profitability Deep Dive](docs/screenshots/02_Profitability_Deep_Dive.png)

### Native AI Visuals
![Native AI Visuals](docs/screenshots/03_AI_Visuals.png)

### DAX Measures Showcase
![DAX Measures Showcase](docs/screenshots/04_DAX_Measures_Showcase.png)

### Customer & Shipping Analysis
![Customer & Shipping](docs/screenshots/05_Customer_Shipping.png)

## Dataset Source
- Original: Superstore Sales Dataset (Kaggle / public Tableau sample)
- Local file: `data/superstore_dataset.csv`
- License: Public domain / commonly used educational dataset

## Project Structure
```
├── data/
│   └── superstore_dataset.csv          # Cleaned dataset
├── python/
│   └── data_prep.py                    # Python script for data exploration & cleaning
├── powerbi/
│   ├── PowerQuery_Steps.md             # Power Query M code & transformation steps
│   └── DAX_Measures.md                 # Key DAX measures for the model
├── docs/
│   ├── Dashboard_Build_Guide.md        # Step-by-step guide to build the dashboard in Power BI Desktop
│   ├── Native_PowerBI_AI_Visuals.md    # Guide to native AI visuals you can enable
│   └── screenshots/                    # Dashboard screenshots
├── README.md                           # This file
└── LICENSE
```

## Tools Used
- **Python** (pandas, matplotlib, seaborn) – data cleaning, EDA, feature engineering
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
