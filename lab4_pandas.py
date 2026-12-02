"""CSC350 Lab 4: Pandas hands-on
Name:
Roll number:

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# =====================================================================
# Task 1: Load and explore (2 marks)
# =====================================================================
print("\n=== Task 1 ===")
# 1a. Read sales.csv into a DataFrame called df. Print the first 5 rows.
# 1b. Print the shape and the list of column names.
# 1c. Print describe(), rounded to 1 decimal.
# 1d. Print how many DIFFERENT products there are. Hint: .nunique()


# =====================================================================
# Task 2: Select, filter, sort (2.5 marks)
# =====================================================================
print("\n=== Task 2 ===")
# 2a. Print only the product and qty columns, first 3 rows.
# 2b. Print the city of the row with label 3 (use loc).
# 2c. Print all orders from Lahore.
# 2d. Print product, city and price of Electronics orders with
#     price above 1000. Hint: two conditions, & and brackets.
# 2e. Print the 3 orders with the largest qty (product and qty only).


# =====================================================================
# Task 3: Analyse (3 marks)
# =====================================================================
print("\n=== Task 3 ===")
# 3a. Add a column "revenue" = qty * price. Print the total revenue.
# 3b. Print total revenue for each category.
# 3c. Print total revenue for each city, largest first.
# 3d. Print the top 3 products by total qty sold.
# 3e. Print the order_id, product and revenue of the biggest order.
#     Hint: idxmax() gives the row label; use it with loc.
# 3f. Add a column "size": "Big" if revenue is 3000 or more, else "Small".
#     Print how many Big and Small orders there are.


# =====================================================================
# Task 4: Clean messy data (2.5 marks)
# =====================================================================
print("\n=== Task 4 ===")
# 4a. Read sales_messy.csv into m. Print how many values are missing
#     in each column.
# 4b. Remove duplicate rows.
# 4c. Fix the city names: remove extra spaces and use Title Case.
#     Hint: .str.strip().str.title()
# 4d. Convert qty to numbers; anything that is not a number becomes NaN.
# 4e. Fill missing prices with the MEDIAN price.
# 4f. Drop rows that still have missing values. Print m and its shape.
# 4g. Save the result as sales_clean.csv without the index.
