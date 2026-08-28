import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/logistics_dataset.csv")
print(df.describe(include="all"))
print("\nCorrelation matrix:\n", df.select_dtypes("number").corr())

# Average cost by transportation mode
df.groupby("Transportation_Mode")["Transportation_Cost_INR"].mean().sort_values().plot(kind="bar")
plt.title("Average Transportation Cost by Mode")
plt.ylabel("Average Cost (INR)")
plt.tight_layout(); plt.savefig("visualizations/01_cost_by_mode.png", dpi=180); plt.show()

# Delivery-time distribution
plt.hist(df["Delivery_Time_days"], bins=25)
plt.title("Distribution of Delivery Time")
plt.xlabel("Delivery Time (days)"); plt.ylabel("Shipments")
plt.tight_layout(); plt.savefig("visualizations/02_delivery_distribution.png", dpi=180); plt.show()

# Distance-cost relationship
plt.scatter(df["Delivery_Distance_km"], df["Transportation_Cost_INR"], alpha=.55)
plt.title("Distance vs Transportation Cost")
plt.xlabel("Distance (km)"); plt.ylabel("Cost (INR)")
plt.tight_layout(); plt.savefig("visualizations/03_distance_cost.png", dpi=180); plt.show()
