import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create visualizations comparing Reading and London house price growth and affordability trends.

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = pd.read_csv(os.path.join(project_root, "data", "processed", "affordability_results.csv"))

plt.figure(figsize=(10,6))

sns.lineplot(
    data=data,
    x="year",
    y="price",
    hue="town"
)

plt.title("Reading vs London House Price Growth")
plt.ylabel("Average House Price (£)")
plt.xlabel("Year")

output_path = os.path.join(project_root, "outputs", "reading_vs_london.png")
plt.savefig(output_path)

plt.close()


plt.figure(figsize=(10,6))

sns.lineplot(
    data=data,
    x="year",
    y="affordability_ratio",
    hue="town"
)

plt.title("Housing Affordability Ratio")
plt.ylabel("Price to Income Ratio")
plt.xlabel("Year")

trend_path = os.path.join(project_root, "outputs", "affordability_trend.png")
plt.savefig(trend_path)

print("Charts created")