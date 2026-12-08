# Native Power BI AI Visuals for the Sales Performance Dashboard

Power BI includes several built-in AI-powered visuals and features that require no external models or Python. You can add them directly in Power BI Desktop after loading the Superstore data and creating the basic measures.

These features use the data in your model and work especially well with sales, profit, category, region, segment, and date fields.

## 1. Key Influencers Visual
**What it does**: Shows which factors most influence a metric (e.g., high vs. low profit or sales).

**How to add**:
1. Insert → Key Influencers
2. Analyze: `Total Profit` (or `Total Sales`)
3. Explain by: Category, Sub-Category, Region, Segment, Discount, Quantity, etc.

**Useful insights on Superstore data**:
- High discounts often drive lower profit
- Certain sub-categories (Tables, Bookcases) appear as negative influencers
- Technology and specific regions frequently show as positive drivers

**Tips**:
- Use it on a dedicated “Insights” page
- Add a slicer for Year or Region so users can see what drives results in different contexts

## 2. Decomposition Tree
**What it does**: Lets users drill from a high-level metric (e.g., Total Sales) down through dimensions in any order they choose.

**How to add**:
1. Insert → Decomposition Tree
2. Analyze: `Total Sales` or `Total Profit`
3. Explain by: Category, Sub-Category, Region, Segment, State, Year, etc.

**Useful for**:
- Exploring why sales or profit changed
- Ad-hoc root-cause analysis without pre-building every visual

## 3. Anomaly Detection (on Line Charts)
**What it does**: Automatically flags unusual points on a time series (sales or profit over time).

**How to enable**:
1. Create a line chart with Order Date (or Month) on the axis and Total Sales / Total Profit as the value
2. Select the visual → Analytics pane → Anomaly detection → On
3. Adjust sensitivity if needed

**Useful for**:
- Spotting unexpected sales spikes or drops by month
- Quickly investigating outliers

## 4. Forecasting (on Line Charts)
**What it does**: Projects future values based on historical trend and seasonality.

**How to enable**:
1. Same line chart as above (monthly Sales or Profit)
2. Analytics pane → Forecast → On
3. Set forecast length (e.g., 3–6 months) and confidence interval

**Note**: Works best when you have at least a couple of years of monthly data (this dataset covers multiple years).

## 5. Q&A Visual
**What it does**: Natural-language question box. Users type questions and get visuals.

**How to add**:
1. Insert → Q&A
2. Example questions to try:
   - “total sales by category”
   - “profit by region”
   - “top 10 products by sales”
   - “sales trend by month”
   - “average discount by segment”

**Tips**:
- Teach it synonyms if needed (Modeling → Q&A setup)
- Place it on an overview page so users can explore freely

## 6. Smart Narrative
**What it does**: Automatically generates a written summary of the visuals on the page (or a selected visual).

**How to add**:
1. Insert → Smart Narrative
2. It reads the current page context (respects slicers)
3. You can edit the generated text or add your own narrative that mixes static text + dynamic values

**Useful for**:
- Executive summary page
- Automatically updating commentary when filters change

## Recommended Placement in the Dashboard

| Page                  | AI Visual(s)                  | Purpose                          |
|-----------------------|-------------------------------|----------------------------------|
| Executive Overview    | Smart Narrative + Forecast    | High-level summary + outlook     |
| Profitability         | Key Influencers               | What drives profit/loss          |
| Insights / Explore    | Decomposition Tree + Q&A     | Ad-hoc analysis                  |
| Trends                | Anomaly Detection + Forecast  | Unusual months and future view   |

## Quick Tips
- All of these work with the existing data model and DAX measures already documented.
- They respect report-level and page-level filters/slicers.
- Key Influencers and Decomposition Tree work best when you give them several relevant categorical columns.
- Forecasting and anomaly detection need a continuous date axis (use the Calendar table).

No additional data preparation or external AI services are required — these are all native Power BI features.

---
*Add any of these visuals after you complete the basic dashboard build described in `Dashboard_Build_Guide.md`.*
