# Dashboard Build Guide – Power BI Desktop

## Prerequisites
- Power BI Desktop installed
- Dataset: `data/superstore_dataset.csv`

## Step 1: Import Data
1. Open Power BI Desktop → Get Data → Text/CSV.
2. Select the CSV file.
3. Click **Transform Data**.

## Step 2: Apply Transformations
Follow the exact steps in `../powerbi/PowerQuery_Steps.md`.
- Fix data types
- Add calculated columns (Year, Month, Ship Days, Profit Margin)
- Create Calendar table (via DAX after closing)

## Step 3: Data Model
1. Close & Apply.
2. In Model view:
   - Create relationship: Calendar[Date] → Sales[order_date]
   - Hide raw columns that are not needed in visuals if desired.
   - (Optional) Create dimension tables for Category, Region, Segment by duplicating and removing duplicates.

## Step 4: Add Measures
Create a new table named `Measures` (Enter Data → blank) or add measures directly to Sales.
Copy all measures from `../powerbi/DAX_Measures.md`.

## Step 5: Build Visuals (Recommended Layout)

### Page 1: Executive Overview
- **KPI Cards** (top row):
  - Total Sales
  - Total Profit
  - Profit Margin %
  - Order Count
- **Line Chart**: Sales & Profit over time (Order Date / Month)
- **Bar Chart**: Sales by Category
- **Donut / Pie**: Sales by Segment
- **Map or Bar**: Sales by Region / State
- **Slicers**: Year, Region, Segment, Category

### Page 2: Profitability Deep Dive
- Profit by Sub-Category (bar, sorted)
- Scatter: Discount vs Profit
- Treemap: Sales by Category & Sub-Category
- Top 10 Products by Sales (table or bar)

### Page 3: Customer & Shipping
- Top Customers by Sales
- Average Ship Days by Ship Mode (if available) or Region
- Profit Margin by Segment

## Step 6: Formatting & Interactivity
- Use a consistent color theme (e.g., blue/teal for sales, green/red for profit/loss)
- Enable cross-filtering
- Add titles, tooltips with extra measures
- Publish to Power BI Service if desired

## Expected Insights
- Technology usually has highest sales
- Some sub-categories (Tables, Bookcases) often show losses due to high discounts
- Consumer segment is largest
- West and East regions typically strongest

## Screenshots
Add your final dashboard screenshots to the `docs/` folder and update this guide.

---
*Built for educational and portfolio purposes.*
