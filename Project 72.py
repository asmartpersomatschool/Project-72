#Students have to create visualizations to check the composition of data and represent data varying with time.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Weather Dataset.csv")

df["Summary"].value_counts().plot(kind="bar")
plt.title("Composition of Weather Conditions")
plt.xlabel("Weather Condition")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

df["Formatted Date"] = pd.to_datetime(df["Formatted Date"])

df.groupby("month")["Temperature (C)"].mean().plot(
    kind="line",
    marker="o"
)

plt.title("Average Temperature Over Time")
plt.xlabel("Month")
plt.ylabel("Average Temperature (°C)")
plt.xticks(range(1, 13))
plt.grid()
plt.show()