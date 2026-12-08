# Power Query Transformation Steps (M Language)

Use these steps when importing the dataset into Power BI Desktop.

## 1. Get Data
- Home → Get Data → Text/CSV → select `superstore_dataset.csv`
- Click Transform Data

## 2. Power Query Editor Steps

```m
let
    Source = Csv.Document(File.Contents("path/to/superstore_dataset.csv"), [Delimiter=",", Columns=19, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{
        {"order_id", type text},
        {"order_date", type date},
        {"ship_date", type date},
        {"customer", type text},
        {"manufactory", type text},
        {"product_name", type text},
        {"segment", type text},
        {"category", type text},
        {"subcategory", type text},
        {"region", type text},
        {"zip", type text},
        {"city", type text},
        {"state", type text},
        {"country", type text},
        {"discount", type number},
        {"profit", type number},
        {"quantity", Int64.Type},
        {"sales", type number},
        {"profit_margin", type number}
    }),
    #"Added Order Year" = Table.AddColumn(#"Changed Type", "Order Year", each Date.Year([order_date]), Int64.Type),
    #"Added Order Month" = Table.AddColumn(#"Added Order Year", "Order Month", each Date.Month([order_date]), Int64.Type),
    #"Added Order Month Name" = Table.AddColumn(#"Added Order Month", "Order Month Name", each Date.ToText([order_date], "MMMM"), type text),
    #"Added Ship Days" = Table.AddColumn(#"Added Order Month Name", "Ship Days", each Duration.Days([ship_date] - [order_date]), Int64.Type),
    #"Added Profit Margin %" = Table.AddColumn(#"Added Ship Days", "Profit Margin %", each if [sales] = 0 then 0 else [profit] / [sales], type number)
in
    #"Added Profit Margin %"
```

## 3. Create Calendar Table (recommended)
In Power Query or DAX:

**DAX Calendar Table:**
```dax
Calendar = 
ADDCOLUMNS(
    CALENDAR(MIN(Sales[order_date]), MAX(Sales[order_date])),
    "Year", YEAR([Date]),
    "Month Number", MONTH([Date]),
    "Month Name", FORMAT([Date], "MMMM"),
    "Quarter", "Q" & FORMAT([Date], "Q"),
    "YearMonth", FORMAT([Date], "YYYY-MM")
)
```

Mark as Date Table.

## 4. Relationships
- Calendar[Date] → Sales[order_date] (one-to-many)
- Optional: Create dimension tables for Category, Region, Segment if needed (star schema).

## 5. Close & Apply
Then proceed to the model and add DAX measures.
