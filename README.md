# Superstore Profitability Analysis

## Project Overview
This project analyzes retail sales data from the Superstore dataset using Python, Pandas, and Matplotlib to identify key drivers of profitability. The goal was to determine which products, categories, regions, and states contribute most to profit and loss and provide data-driven business recommendations.

## Business Problem
Management wants to understand:

- Which product categories generate the most profit?
- Which products and states contribute to losses?
- How discounts impact profitability
- Which regions and markets drive business performance

## Tools & Technologies
- Python
- Pandas
- Matplotlib
- CSV Reporting
- Exploratory Data Analysis (EDA)

## Project Workflow
- Loaded and explored Superstore sales data using Pandas.
- Calculated company-wide KPIs including Sales, Profit, and Profit Margin.
- Analyzed profitability by category, sub-category, region, state, and product.
- Investigated the relationship between discounts and profitability.
- Generated visualizations and exported analytical reports to CSV files.
- Developed business recommendations based on findings.

## Key Findings
Company Performance
- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Profit Margin: 12.47%

### Category Performance
| Category        | Profit Margin |
| --------------- | ------------: |
| Technology      |        17.40% |
| Office Supplies |        17.04% |
| Furniture       |         2.49% |

Furniture generated significant revenue but delivered substantially lower profitability than other categories.

## Product Insights
- Tables generated a profit margin of -8.56%
- Bookcases generated a profit margin of -3.02%
- High discount levels were associated with many loss-generating products.

### Regional Performance
| Region  | Profit Margin |
| ------- | ------------: |
| West    |        14.94% |
| East    |        13.48% |
| South   |        11.93% |
| Central |         7.92% |


The Central region significantly underperformed other regions.

State Performance

Top Profit States:

- California
- New York
- Washington

Largest Loss States:

- Texas
- Ohio
- Pennsylvania
- Illinois

## Files
- `superstore_project.py` - Main Python analysis script
- `category_summary.csv` - Category-level profitability summary
- `state_summary.csv` - State-level profitability summary
- `bottom_10_states_profit.png` - Chart showing worst states by profit
- `profit_by_region.png` - Chart showing profit by region

## Visualizations

### Profit by Region
![Profit by Region](profit_by_region.png)

### Top 10 States by Profit
![Top 10 States](top_10_states_profit.png)

### Bottom 10 States by Profit
![Bottom 10 States](bottom_10_states_profit.png)

### Discount vs Profit
![Discount vs Profit](discount_vs_profit.png)

## Business Recommendations

1. Review discount policies for Tables and Bookcases, which were the primary loss-generating furniture sub-categories.

2. Investigate pricing and sales strategies in Texas, Ohio, Pennsylvania, and Illinois, which generated significant losses despite substantial sales volume.

3. Expand focus on Technology products, which generated the highest profit and strongest profit margins.

4. Analyze successful sales patterns in California and New York to identify strategies that can be replicated in lower-performing markets.

5. Monitor discount levels closely, as higher discounts were associated with lower profitability across several product categories.

## Business Impact

This analysis identified specific products, categories, and geographic markets responsible for profit gains and losses. The findings can help management optimize discount strategies, focus on high-margin product categories, and improve performance in underperforming states and regions.

## Technical Skills Demonstrated

- Python
- Pandas
- Matplotlib
- Data Cleaning
- Data Aggregation
- GroupBy Analysis
- Business Intelligence
- Data Visualization
- CSV Export Automation
- Exploratory Data Analysis (EDA)
