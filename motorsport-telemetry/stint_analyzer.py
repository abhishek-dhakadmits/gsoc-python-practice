import pandas as pd
import matplotlib.pyplot as plt

# 1. Load endurance race stint data
df = pd.read_csv("stint_data.csv")

# 2. Calculate driver stats (Average lap, Fastest lap, Total fuel used)
summary = df.groupby("Driver").agg(
    Avg_Lap_Sec=("LapTime_Sec", "mean"),
    Fastest_Lap_Sec=("LapTime_Sec", "min"),
    Total_Fuel_L=("Fuel_Used_L", "sum"),
    Max_Tire_Temp_C=("Tire_Temp_C", "max")
).round(2)

print("=== ENDURANCE STINT SUMMARY ===")
print(summary)

# 3. Find the most consistent driver (lowest standard deviation)
consistency = df.groupby("Driver")["LapTime_Sec"].std().round(2)
print("\n=== LAP TIME CONSISTENCY (Lower is better) ===")
print(consistency)

# 4. Plot Lap Time vs Lap Number for each driver
plt.figure(figsize=(8, 4.5))
for driver, group in df.groupby("Driver"):
    plt.plot(group["Lap"], group["LapTime_Sec"], marker="o", linewidth=2, label=driver)

plt.title("Endurance Racing Stint Pace Analysis", fontsize=14, fontweight="bold")
plt.xlabel("Lap Number")
plt.ylabel("Lap Time (seconds)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save the chart image
plt.savefig("lap_pace_chart.png", dpi=150)
print("\nChart saved as 'lap_pace_chart.png'!")
