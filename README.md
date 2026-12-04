# Beverage Sales Analysis — Sep to Nov 2026

## Overview
This project analyzes beverage distribution sales data to explain the revenue drop in November 2026 and identify which customers and products drove it.

Data source: `beverage_distribution_sep_nov_2026.xlsx` (sheet: `raw data`)
Columns: Order_Date, Order_No, Customer, District, Product, Qty_Crates, Revenue_UGX, Payment Method, Salesperson

## Key Findings

### Executive Summary
In November, revenue fell because our top 3 customers did not leave us, they selectively stopped ordering Bell Lager and Pepsi and switched to other products, so the priority is to investigate pricing, stockout, or competitor activity on those two products before offering any discount.

### 1. The drop was concentrated, not company-wide
- Iganga Traders fell 74% (UGX 11.7M → 3.0M)
- Nansana Traders fell 65% (UGX 6.5M → 2.3M)
- Ntinda Mart fell 47% (UGX 8.9M → 4.7M)
- All 3 still ordered in November. No customer was lost completely.

### 2. Bell Lager is the common thread
- Bell Lager 500Ml went to zero for Iganga (2.6M → 0) and Nansana (2.45M → 0), and halved for Ntinda (1.05M → 0.52M)
- Each customer also dropped a different mix: Iganga lost Nile Special, Stoney, and Fanta Orange. Nansana lost Pepsi. Ntinda lost Pepsi and Stoney.
- Customers switched INTO new products: Iganga started Novida, Nansana started Sprite, Ntinda increased Mirinda.

### 3. Recommended Action
- Call Iganga and Nansana: Why did Bell Lager go to zero?
- Call Ntinda: Why did Pepsi go to zero?
- Check for price increase, stockout, or competitor promotion on Bell Lager and Pepsi in November before offering any blanket discount.

## Files
- `beverage_data.py` — Main analysis script (monthly pivot, customer drop, product-level breakdown)
- `beverage_distribution_sep_nov_2026.xlsx` — Raw sales data (sheet: raw data)
- `README.md` — Project summary

## How to Run
1. Install Python + pandas:
   ```bash
   pip install pandas openpyxl