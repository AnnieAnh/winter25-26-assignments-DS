# Assignment 2
# Part 1

import numpy as np
import pandas as pd

def main():
    # 1) Product Data
    product_ids = np.array([1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010])

    # 2-dimensional array: shape (10, 3)
    # Column 0: Current Stock Level (Integers, e.g., 50, 120, 30)
    # Column 1: Average Weekly Sales (Floats, e.g., 15.5, 3.2, 25.0)
    # Column 2: Unit Cost (Floats, e.g., 10.99, 50.50, 5.00)

    inventory_data = np.array([
        [ 50, 15.5, 10.99],
        [120,  3.2, 50.50],
        [ 30, 25.0,  5.00],
        [ 80, 10.0, 12.75],
        [ 60,  7.8,  8.99],
        [ 25, 18.6, 20.00],
        [200,  2.1,  3.49],
        [ 90,  9.4, 15.25],
        [ 40, 12.3,  6.80],
        [ 15, 30.0,  2.99],
    ])
    print("=== Part 1 ===")

    print("Shape of inventory_data:", inventory_data.shape)
    print("Dtype of inventory_data:", inventory_data.dtype)
    print()

    # -----------------------------
    # 2) Basic Calculations and Attributes
    # -----------------------------
    stock = inventory_data[:, 0]
    unit_cost = inventory_data[:, 2]
    total_value = stock * unit_cost

    print("Total Value array (Stock * Unit Cost):")
    print(total_value)
    print()

    # -----------------------------
    # 3) Slicing, Indexing, and Statistics
    # -----------------------------
    # Products 3 through 7 inclusive = index 2 to 6 (slice stops at 7)
    print("Data for products 3 through 7 (inclusive):")
    print(inventory_data[2:7])
    print()

    avg_sales = np.mean(inventory_data[:, 1])
    print("Average Weekly Sales (mean of all 10 products):", avg_sales)
    print()

    print("Unit Cost of product at index 0:", inventory_data[0, 2])
    print()


    ########################################

    # Part 2

    print("=== Part 2 ===")

    target_weeks = 4
    sales = inventory_data[:, 1]

    target_stock = np.ceil(sales * target_weeks)              # desired stock level
    reorder_qty = np.maximum(0, target_stock - stock).astype(int)

    # Underperforming products (simple example rule):
    # low sales < 5 OR too much cover (stock/sales) > 8 weeks
    weeks_of_cover = np.where(sales > 0, stock / sales, np.inf)
    underperforming_mask = (sales < 5) | (weeks_of_cover > 8)

    underperforming_ids = product_ids[underperforming_mask]
    print("Underperforming Product IDs (simple rule):")
    print(underperforming_ids)
    print()

    # Concatenate reorder_qty as a new (4th) column
    final_inventory = np.column_stack([inventory_data, reorder_qty])
    print("Final concatenated NumPy array (Stock, Sales, Cost, Reorder Qty):")
    print(final_inventory)
    print()

    ########################################
    # Part 3
    ########################################

    print("=== Part 3 ===")

    # Create DataFrame from the final NumPy array
    df = pd.DataFrame(final_inventory, columns=["Stock", "Sales", "Cost", "Reorder Qty"])

    # Optional: show product_id in the DataFrame (nice for reading)
    df.insert(0, "Product ID", product_ids)

    # Make Stock and Reorder Qty look like integers
    df["Stock"] = df["Stock"].astype(int)
    df["Reorder Qty"] = df["Reorder Qty"].astype(int)

    print("DataFrame:")
    print(df)
    print()

    # Select and print only 'Stock' and 'Reorder Qty'
    print("Only 'Stock' and 'Reorder Qty' columns:")
    print(df[["Stock", "Reorder Qty"]])
    print()

    # Print the first 5 rows
    print("First 5 rows of the DataFrame:")
    print(df.head(5))


if __name__ == "__main__":
    main()
