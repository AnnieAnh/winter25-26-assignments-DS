import pandas as pd 

### Part 1: Reading and inspecting data

df = pd.read_csv('global_sales.csv')

# Display the first 5 rows of the dataframe
print(df.head())

# Display the data types of all columns
print(df.dtypes)

#-------------------------------------------------

### Part 2: Data Cleaning and Indexing
## 1. Handling Missing Values and Casting:
# Fill Missing Values: Replace the missing values (NaN) in the Units_Sold column with the mean value of the entire column
df["Units_Sold"] = pd.to_numeric(df["Units_Sold"], errors='coerce')
units_mean = df["Units_Sold"].mean()
df["Units_Sold"] = df["Units_Sold"].fillna(units_mean)

# Data Type Casting: Convert the Sales column to a numeric data type (float). 
# Handle any remaining non-numeric values during conversion 
# (e.g., by coercing them to NaN and then filling them with 0).
df["Sales"] = pd.to_numeric(df["Sales"], errors='coerce')
df["Sales"] = df["Sales"].fillna(0).astype(float)

# Casting Dates: Convert the Date column to a proper datetime object.
df["Date"] = pd.to_datetime(df["Date"], errors='coerce')

## 2. Indexing and Setting:
# Use the OrderID column to set a new index for the DataFrame.
df.set_index("OrderID", inplace=True)

# Reset the index, and then set the Date column as the index. 
# This makes the DataFrame suitable for time series analysis.
df = df.reset_index()
df = df.set_index("Date")
df = df.sort_index() # Sort the DataFrame by the new Date index in ascending order.
# Check
print(df.index)
print(df.head().round(2))

#-------------------------------------------------
### Part 3: Filtering, Modifying, and Sorting
## 1. Filtering Data:
    # - Create a new DataFrame named high_value_sales that contains only the sales records 
        # where the Sales amount is greater than $500 AND the Region is 'Europe'. 
    # Print the head of this new DataFrame.

high_value_sales = df[(df["Sales"] > 500) & (df["Region"] == "Europe")]
print(high_value_sales.head().round(2))

## 2. Updating and Adding Columns:
    # - Update a Row: Select a specific row (e.g., the 5th row of the original DataFrame) 
        # and modify its Units_Sold value to 99.
    # - Add a Column: Add a new column named Profit calculated as: Profit = Sales * 0.20.

row_label = df.index[4] # the 5th row of the original DataFrame
df.iloc[4, df.columns.get_loc("Units_Sold")] = 99
print(df.iloc[4][["Units_Sold"]]) # Check

df["Profit"] = df["Sales"] * 0.20
print(df.head().round(2)) # Check

## 3. Sorting Data:
    # - Sort the DataFrame first by Region (ascending) and then by Sales (descending). 
    # Print the first few rows of the sorted DataFrame.
df_sorted = df.sort_values(by=["Region", "Sales"], ascending=[True, False])
print(df_sorted.head().round(2))

#-------------------------------------------------
### Part 4: Grouping and Aggregation (Analysis)
## 1. Regional Performance:
    # - Group the data by Region and calculate the total sum of Sales and the average Units_Sold for each region. 
    # Print the result.
regional_perf = df.groupby("Region").agg(
    total_sales = ("Sales", "sum"),
    avg_units_sold = ("Units_Sold", "mean")
)    
print(regional_perf.round(2))

##  2. Product Deep Dive:
    # - Group the data by Product and find the maximum Profit achieved for each product type. Print the result.
product_profit_max = df.groupby("Product").agg(
    max_profit = ("Profit", "max")
)
print(product_profit_max.round(2))

## 3. Time Series Analysis (Bonus/Challenge):
    # - Since the Date column is the index, use a time-based resampling method (e.g., .resample('M')) 
        # to calculate the monthly total sales. Print the result.
monthly_sales_df = df["Sales"].resample('ME').sum().to_frame(name="monthly_total_sales")
print(monthly_sales_df.round(2))