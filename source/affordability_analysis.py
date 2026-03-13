import pandas as pd
import os

# Analyze housing affordability in Reading and London.

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
prices = pd.read_csv(os.path.join(project_root, "data", "processed", "cleaned_prices.csv"))
income = pd.read_csv(os.path.join(project_root, "data", "raw", "income_data.csv"))

cities = prices[prices["town"].isin(["READING","LONDON"])]

city_prices = cities.groupby(["town","year"])["price"].mean().reset_index()

merged = pd.merge(city_prices, income, on=["town","year"])

merged["affordability_ratio"] = merged["price"] / merged["median_income"]

output_path = os.path.join(project_root, "data", "processed", "affordability_results.csv")
merged.to_csv(output_path, index=False)

print("Affordability analysis complete")