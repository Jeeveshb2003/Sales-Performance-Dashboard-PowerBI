# Key DAX Measures for Sales Performance Dashboard

Create these measures in the Sales table (or a dedicated Measures table).

## Core KPIs

```dax
Total Sales = SUM(Sales[sales])

Total Profit = SUM(Sales[profit])

Total Quantity = SUM(Sales[quantity])

Order Count = DISTINCTCOUNT(Sales[order_id])

Profit Margin % = 
DIVIDE([Total Profit], [Total Sales], 0)

Average Discount = AVERAGE(Sales[discount])

Average Order Value = DIVIDE([Total Sales], [Order Count], 0)
```

## Time Intelligence

```dax
Sales YTD = TOTALYTD([Total Sales], Calendar[Date])

Sales PY = CALCULATE([Total Sales], SAMEPERIODLASTYEAR(Calendar[Date]))

Sales YoY % = 
DIVIDE([Total Sales] - [Sales PY], [Sales PY], 0)

Profit YTD = TOTALYTD([Total Profit], Calendar[Date])

Profit PY = CALCULATE([Total Profit], SAMEPERIODLASTYEAR(Calendar[Date]))
```

## Category / Segment Helpers

```dax
Sales by Category Rank = 
RANKX(ALL(Sales[category]), [Total Sales], , DESC)

Top Category = 
CALCULATE(
    MAX(Sales[category]),
    TOPN(1, ALL(Sales[category]), [Total Sales], DESC)
)
```

## Conditional Formatting / Flags

```dax
Profit Status = 
IF([Total Profit] > 0, "Profitable", "Loss")

High Discount Flag = 
IF(AVERAGE(Sales[discount]) > 0.3, "High Discount", "Normal")
```

## Tips
- Create a blank table called `Measures` and put all measures there for cleanliness.
- Use these in cards, charts, and tooltips.
- Format numbers appropriately (currency for Sales/Profit, percentage for margins).
