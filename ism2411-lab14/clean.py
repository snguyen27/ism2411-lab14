
#----------Self-Assessment--------

#1. I think filling mussing values deels the most ambiguous to me because using the mean does not mean that the 
# missing value is actually close to the average. I would want to know why the data is missing and look at the other values in the column before deciding whether filling it with the mean is appropriate.

#2. I think someone could understand some of my decisions, but I could explain it more clearly. 
# For example, instead of just saying that I filled missing quantities with the mean, I could explain that it helps preserve sales records without removing entire rows.

#3. I was surprised to find the high quantity of 9,999. At first, I thought the dataset just had some missing values and formatting issues, but I realized that it also contained unrealisted values that could affect the analysis. 


#---------Exercise 1------------
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())

# Data Quality Issues Observed:

#1. order_id contains missing values and is a required identifier.
#2. order_date contains missing values and may contain invalid date strings. 
#3. unit_price is stored as an object because dollar signs and commas are present.

#----------Exercise 2------------
df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

#---------Exercise 3------------

print("Shape before:", df.shape)

df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)
print(df.isnull().sum())

# We fill missing quantity_sold values with the mean because quantity_sold 
# is numeric, and it preserves the sales records.

# We drop rows missing order_id or order_date because they are essential 
# identifiers for tracking sales.

#----------Exercise 4------------

df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)

print("NaT values:", df["order_date"].isna().sum())

df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)

#----------Exercise 5---------

duplicates = df.duplicated().sum()

print("Duplicate rows:", duplicates)

if duplicates > 0:
    df = df.drop_duplicates()

print("shape after removing duplicates:", df.shape)

#----------Exercise 6-----------

print(df.describe())

df = df[df["quantity_sold"] != 9999]
print("Shape after removing quantity _sold = 9999:", df.shape)

# We remove rows with quantity_sold of 9,999 because this is a placeholder value, which is not a legitimate sales quantity. 

#---------Exercise 7--------------

df.to_csv("data/clean_sales.csv", index=False)
clean_df = pd.read_csv("data/clean_sales.csv")

print("\nReloaded without parse_dates:")
print(clean_df.info())

clean_df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nReloaded with parse_dates:")
print(clean_df.info())