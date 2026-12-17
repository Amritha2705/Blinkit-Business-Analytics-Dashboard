
# Import the libraries required for data analysis and visualization
import pandas as pd
import numpy as np
import plotly.express as px


# Load the Blinkit dataset from the data folder
df = pd.read_csv("data/blinkit_data.csv")


# -------------------- DATA UNDERSTANDING --------------------

# Display the first 5 rows to get a quick look at the dataset
print(df.head())

# Check how many rows and columns are present in the dataset
print(df.shape)

# Display all column names
print(df.columns)

# Check column data types and identify missing values
df.info()

# Count missing values in each column
print(df.isnull().sum())

# Get a statistical summary of numerical columns
print(df.describe())

# Check whether the dataset contains duplicate rows
print("Duplicate rows:", df.duplicated().sum())


# -------------------- DATA CLEANING --------------------

# Check the different labels available in the Fat Content column
print(df["Item_Fat_Content"].unique())

# Standardize inconsistent labels into two common categories
# LF and low fat are changed to Low Fat
# reg is changed to Regular
df["Item_Fat_Content"] = df["Item_Fat_Content"].replace({
    "low fat": "Low Fat",
    "LF": "Low Fat",
    "reg": "Regular"
})

# Verify that the labels have been cleaned
print(df["Item_Fat_Content"].unique())


# -------------------- HANDLING MISSING ITEM WEIGHT --------------------

# Check how many Item Weight values are missing before cleaning
print(df["Item_Weight"].isnull().sum())

# Check whether the same product has different recorded weights
# This helps us decide whether product-wise filling is suitable
weight_check = df.groupby("Item_Identifier")["Item_Weight"].nunique()

print("Products with different weights:", (weight_check > 1).sum())

# Fill missing weights using the average weight of the same product
df["Item_Weight"] = df.groupby("Item_Identifier")["Item_Weight"].transform(
    lambda x: x.fillna(x.mean())
)

# Check how many missing weights are still left
print("Missing weights after product-wise cleaning:", df["Item_Weight"].isnull().sum())

# Display the products whose weights are still missing
missing_weight_rows = df[df["Item_Weight"].isnull()]

print(missing_weight_rows[["Item_Identifier", "Item_Type", "Item_Weight"]])

# Fill the remaining missing weights using the median of their item category
df["Item_Weight"] = df.groupby("Item_Type")["Item_Weight"].transform(
    lambda x: x.fillna(x.median())
)

# Verify that all missing Item Weight values have been handled
print("Missing weights after cleaning:", df["Item_Weight"].isnull().sum())


# -------------------- CHECKING REMAINING MISSING VALUES --------------------

# Check missing values across all columns after weight cleaning
print("Missing values in each column:")
print(df.isnull().sum())


# -------------------- ANALYSING OUTLET SIZE --------------------

# Check the distribution of outlet sizes across different location types
# This helps us understand the relationship before filling missing Outlet Size values
print(df.groupby("Outlet_Location_Type")["Outlet_Size"].value_counts())


# Check the number of missing outlet sizes for each outlet
print(df.groupby("Outlet_Identifier")["Outlet_Size"].apply(
    lambda x: x.isnull().sum()
))


# Check the recorded outlet size for each outlet
print(df.groupby("Outlet_Identifier")["Outlet_Size"].unique())

# Check which outlet type belongs to each outlet
print(df.groupby("Outlet_Identifier")["Outlet_Type"].unique())

# Replace missing outlet sizes with "Unknown"
# We don't have enough information to confidently identify their actual sizes
df["Outlet_Size"] = df["Outlet_Size"].fillna("Unknown")

# Check whether any missing values are left
print("Missing Outlet Size values:", df["Outlet_Size"].isnull().sum())

# Check the updated outlet size categories
print(df["Outlet_Size"].value_counts())

# Check the minimum and maximum item visibility values
print("Minimum visibility:", df["Item_Visibility"].min())
print("Maximum visibility:", df["Item_Visibility"].max())

# Count products with zero visibility
print("Zero visibility records:", (df["Item_Visibility"] == 0).sum())


# Count how many items have zero visibility in each category
zero_visibility = df[df["Item_Visibility"] == 0]

print(zero_visibility["Item_Type"].value_counts())

# Display statistical details of Item Visibility
print(df["Item_Visibility"].describe())

# Check how many records have zero visibility
print("Zero visibility records:", (df["Item_Visibility"] == 0).sum())


# Check whether products with zero visibility have other visibility values
visibility_check = df.groupby("Item_Identifier")["Item_Visibility"].agg(
    ["min", "max"]
)

# Count products that have both zero and non-zero visibility records
zero_and_nonzero = visibility_check[
    (visibility_check["min"] == 0) &
    (visibility_check["max"] > 0)
]

print("Products with both zero and non-zero visibility:", len(zero_and_nonzero))


# Get products that have at least one zero visibility record
zero_visibility_products = df[df["Item_Visibility"] == 0]["Item_Identifier"].nunique()

# Display the number of unique products
print("Unique products with zero visibility:", zero_visibility_products)

# Count unique products that have at least one zero visibility record
zero_visibility_products = df[df["Item_Visibility"] == 0]["Item_Identifier"].nunique()

# Display the result
print("Unique products with zero visibility:", zero_visibility_products)

# Check the different years in which outlets were established
print("Outlet establishment years:")
print(sorted(df["Outlet_Establishment_Year"].unique()))

# Check the earliest and latest outlet establishment years
print("Oldest outlet year:", df["Outlet_Establishment_Year"].min())
print("Latest outlet year:", df["Outlet_Establishment_Year"].max())


# Check missing values in every column
print("Missing values after cleaning:")
print(df.isnull().sum())

# Check whether any duplicate rows remain
print("Duplicate rows:", df.duplicated().sum())

# Check the final dataset size
print("Final dataset shape:", df.shape)

# Check the data types of all columns
print("\nColumn data types:")
print(df.dtypes)

"""# Save the cleaned dataset as a new CSV file
df.to_csv("data/blinkit_cleaned.csv", index=False)

# Confirm that the cleaned dataset has been saved
print("Cleaned dataset saved successfully!")"""




# EXPLORATORY DATA ANALYSIS (EDA)

# Calculate the total sales of all products
total_sales = df["Item_Outlet_Sales"].sum()

# Calculate the average sales per record
average_sales = df["Item_Outlet_Sales"].mean()

# Count the number of unique products
total_items = df["Item_Identifier"].nunique()

# Display the results
print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("Number of Items:", total_items)



# Find the top 10 products based on total sales

# Group products and calculate their total sales across all outlets
top_products = df.groupby("Item_Identifier")["Item_Outlet_Sales"].sum()

# Sort products from highest to lowest sales
top_products = top_products.sort_values(ascending=False)

# Select the top 10 products
top_10_products = top_products.head(10)

# Display the results
print("Top 10 Selling Products:")
print(top_10_products)



# Calculate average sales for each outlet type

# Group the dataset by outlet type and calculate average sales
outlet_sales = df.groupby("Outlet_Type")["Item_Outlet_Sales"].mean()

# Sort outlet types from highest to lowest average sales
outlet_sales = outlet_sales.sort_values(ascending=False)

# Display the results
print("Average Sales by Outlet Type:")
print(outlet_sales)



# Calculate total sales for each outlet location type

# Group the data by location and add up the sales
location_sales = df.groupby("Outlet_Location_Type")["Item_Outlet_Sales"].sum()

# Sort locations from highest to lowest sales
location_sales = location_sales.sort_values(ascending=False)

# Display the results
print("Total Sales by Outlet Location:")
print(location_sales)

# Calculate total sales for each product category

# Group products by item type and calculate their total sales
item_type_sales = df.groupby("Item_Type")["Item_Outlet_Sales"].sum()

# Sort categories from highest to lowest sales
item_type_sales = item_type_sales.sort_values(ascending=False)

# Display the results
print("Total Sales by Item Type:")
print(item_type_sales)


# Calculate the average MRP for each product category

# Group products by item type and calculate their average MRP
item_mrp = df.groupby("Item_Type")["Item_MRP"].mean()

# Sort categories from highest to lowest average MRP
item_mrp = item_mrp.sort_values(ascending=False)

# Display the results
print("Average MRP by Item Type:")
print(item_mrp)



# Count the number of products in each fat content category
fat_content = df["Item_Fat_Content"].value_counts()

# Display the results
print("Fat Content Distribution:")
print(fat_content)



# Analyse how outlet establishment year relates to sales

# Group the data by establishment year and calculate total sales
yearly_sales = df.groupby("Outlet_Establishment_Year")["Item_Outlet_Sales"].sum()

# Sort the years in ascending order
yearly_sales = yearly_sales.sort_index()

# Display the results
print("Total Sales by Outlet Establishment Year:")
print(yearly_sales)


# Calculate total sales for each outlet size
size_sales = df.groupby("Outlet_Size")["Item_Outlet_Sales"].sum()

# Sort the results from highest to lowest sales
size_sales = size_sales.sort_values(ascending=False)

# Display the results
print("Total Sales by Outlet Size:")
print(size_sales)


# Load the cleaned dataset for dashboard development
df = pd.read_csv("data/blinkit_cleaned.csv")

# Display the first five rows to confirm successful loading
print(df.head())