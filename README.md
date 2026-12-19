# E-Commerce Supply Chain & Fulfillment Analytics

An end-to-end data analytics project using the Brazilian E-Commerce Public Dataset by Olist to examine order fulfillment, delivery performance, geographic patterns, product demand, seller performance, and customer experience.

## Project Overview

This project analyzes e-commerce operational data to identify delivery performance patterns, geographic differences, product sales trends, and the relationship between delivery timeliness and customer review scores.

The workflow covers data profiling, data quality validation, data cleaning, relational database development, analytical SQL views, and business-focused analysis using Python and SQL.

## Dataset

**Brazilian E-Commerce Public Dataset by Olist**

Source: [Kaggle - Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains information about orders, customers, sellers, products, payments, reviews, and geolocation.

### Data Coverage

| Dataset | Records |
|---|---:|
| Orders | 99,441 |
| Customers | 99,441 |
| Order Items | 112,650 |
| Payments | 103,886 |
| Reviews | 99,224 |
| Products | 32,951 |
| Sellers | 3,095 |
| Geolocation (after deduplication) | 738,332 |

Eight cleaned datasets were loaded into the SQLite database, containing **1,289,020 records** in total.

## Tools & Technologies

- **Python** - Data profiling, cleaning, validation, and analysis
- **Pandas** - Data manipulation and preprocessing
- **SQL** - Data analysis, joins, aggregations, and analytical views
- **SQLite** - Relational database storage and querying
- **Power BI** - Planned business intelligence dashboard

## Project Workflow

1. **Data Profiling** - Examined dataset structure, missing values, duplicates, and key fields.
2. **Data Quality Validation** - Checked primary keys, foreign keys, composite keys, business rules, and data anomalies.
3. **Data Cleaning** - Standardized data types, removed exact duplicate geolocation records, and preserved relevant missing values.
4. **Database Development** - Built an SQLite database with eight staging tables, indexes, and analytical views.
5. **Data Reconciliation** - Compared source data with analytical views to verify record counts and aggregated values.
6. **Business Analysis** - Analyzed fulfillment KPIs, geographic performance, seller performance, product categories, and customer experience.
7. **Power BI Dashboard** - Planned as the next project phase.

## Key Findings

### 1. Order Fulfillment Performance

Using strict eligibility criteria for delivered orders with complete and chronologically valid delivery timestamps:

| Metric | Result |
|---|---:|
| Eligible Delivered Orders | 96,281 |
| On-Time Orders | 88,459 |
| Late Orders | 7,822 |
| On-Time Delivery Rate | 91.88% |
| Late Delivery Rate | 8.12% |
| Average Delivery Time | 12.57 days |

### 2. Geographic Delivery Performance

Some states showed higher late-delivery rates within the eligible order population:

| State | Eligible Orders | Late Rate |
|---|---:|---:|
| Alagoas (AL) | 397 | 23.93% |
| MaranhÃ£o (MA) | 714 | 19.75% |
| Bahia (BA) | 3,252 | 14.02% |
| Rio de Janeiro (RJ) | 12,330 | 13.50% |

These figures indicate geographic differences in delivery outcomes. They do not establish the causes of delays.

### 3. Product Category Performance

- Health & Beauty recorded the highest product sales value at approximately **R$1.26 million**.
- Watches & Gifts followed with approximately **R$1.21 million**.
- Bed Bath & Table recorded the highest item volume, with **11,115 items**.
- Computers had a high average item price of approximately **R$1,098.34**, based on 203 items.

Product sales value represents the sum of item prices and excludes freight charges.

### 4. Customer Experience

Review scores differed between late and on-time deliveries:

| Metric | Late Delivery | On-Time Delivery |
|---|---:|---:|
| Average Review Score | 2.57 | 4.29 |
| Low Ratings (1-2) | 54.04% | 9.23% |
| High Ratings (4-5) | 34.59% | 82.78% |

The results show an association between delivery timeliness and customer review scores. They should not be interpreted as proof of causation.

## Data Quality Considerations

The project applies explicit validation rules and preserves anomalies rather than silently modifying questionable records.

Examples include:
- Delivery timestamp inconsistencies.
- Delivered orders with missing delivery timestamps.
- Payment records with zero installments.
- Geolocation records with coordinates outside Brazil.
- Multiple review records associated with an order.

These cases are retained or flagged where appropriate and considered when defining analytical populations.

## Repository Structure

```text
supply-chain-analytics/
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ raw/
â”‚   â””â”€â”€ processed/
â”œâ”€â”€ db/
â”œâ”€â”€ docs/
â”œâ”€â”€ powerbi/
â”œâ”€â”€ reports/
â”œâ”€â”€ sql/
â”‚   â”œâ”€â”€ analysis/
â”‚   â”œâ”€â”€ investigation/
â”‚   â””â”€â”€ views/
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ analysis/
â”‚   â”œâ”€â”€ cleaning/
â”‚   â”œâ”€â”€ database/
â”‚   â”œâ”€â”€ investigation/
â”‚   â”œâ”€â”€ profiling/
â”‚   â””â”€â”€ validation/
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
```

Raw data, processed datasets, and local database files are excluded from version control.

## Project Status

**Completed**
- Data profiling and exploration
- Data quality validation
- Data cleaning and quality flags
- SQLite database development
- Analytical SQL views
- Source-to-view reconciliation
- Fulfillment, geographic, seller, category, and customer experience analysis

**In Progress**
- Power BI dashboard development
- Project documentation and final presentation

## Limitations

This analysis focuses on the operational information available in the Olist dataset. It does not measure warehouse stock levels, warehouse capacity, inventory utilization, or workforce productivity because the dataset does not provide those details.

The findings are descriptive and should not be interpreted as evidence of causation.

