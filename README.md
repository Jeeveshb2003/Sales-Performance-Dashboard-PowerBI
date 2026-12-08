# Sales Performance Dashboard – Power BI

Interactive sales performance dashboard built in **Power BI Desktop** using Power Query and DAX.

## What I Built
- Multi-page dashboard covering Executive Overview, Profitability Deep Dive, and Customer & Shipping analysis
- KPI cards for Total Sales, Total Profit, Profit Margin %, and Order Count
- Visuals for category, segment, and regional performance
- Custom DAX measures and Power Query transformations on the Sample Superstore dataset (2019–2022)
- Python script for initial data preparation and cleaning

## Tech Stack
- **Power BI Desktop** – dashboard design and visualization
- **Power Query (M)** – data import, cleaning, and model preparation
- **DAX** – calculated measures (sales, profit, margin, etc.)
- **Python** – data preparation (`scripts/data_prep.py`)

## Dataset
Sample Superstore sales data (~10,000 orders), publicly available from Tableau/Kaggle.

## Screenshots
Dashboard visuals are in the `docs/screenshots/` folder.

## Project Structure
```
├── data/                  # Dataset
├── scripts/               # Python data prep
├── powerbi/               # Power Query steps & DAX measures
├── docs/                  # Screenshots & supporting notes
└── README.md
```

## Author
Jeevesh Bhatia  
GitHub: [Jeeveshb2003](https://github.com/Jeeveshb2003)

## License
MIT License
