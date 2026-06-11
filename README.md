# Superstore Profitability Analysis

## Project Overview
This project analyzes Superstore sales data using Python to identify profitability trends across categories, regions, states, and products.

## Business Question
What factors are driving or reducing profitability in the Superstore business?

## Tools Used
- Python
- Pandas
- Matplotlib
- CSV exports

## Key Findings
- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Profit Margin: 12.47%
- Furniture had the weakest profitability at 2.49%.
- Tables and Bookcases were the main loss-driving Furniture sub-categories.
- Texas, Ohio, Pennsylvania, and Illinois were among the largest loss-generating states.
- Higher discounts appear connected to lower profitability, especially in Tables and Bookcases.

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
