import pandas as pd
import glob

# Clean property transaction data.

files = glob.glob("C:/Data_Analyst_Project/Housing_project/data/raw/land_registry_*.csv")

columns = [
"transaction_id",
"price",
"date",
"postcode",
"property_type",
"old_new",
"duration",
"paon",
"saon",
"street",
"locality",
"town",
"district",
"county",
"ppd_category",
"record_status"
]

df_list = []

for file in files:
    df = pd.read_csv(file, names=columns)
    df_list.append(df)

df = pd.concat(df_list, ignore_index=True)


df["date"] = pd.to_datetime(df["date"])

df["year"] = df["date"].dt.year

df["price"] = pd.to_numeric(df["price"], errors="coerce")

df = df.dropna(subset=["price"])

df.to_csv("C:/Data_Analyst_Project/Housing_project/data/processed/cleaned_prices.csv", index=False)

print("Cleaned dataset saved")