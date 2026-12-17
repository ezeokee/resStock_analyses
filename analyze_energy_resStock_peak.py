import pandas as pd
import matplotlib.pyplot as plt

#  read resStock data for single-family detached homes in Michigan
df = pd.read_csv("up00-mi-single-family_detached.csv")

electricity = "out.electricity.total.energy_consumption..kwh"

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["month"] = df["timestamp"].dt.month
df["hour"] = df["timestamp"].dt.hour


# calculate average electricity consumption for each month
monthly_avg = df.groupby("month")[electricity].mean()

# display monthly averages
print("Monthly average electricity consumption:")
print(monthly_avg)

# identify the month with the highest average consumption
peak_month = monthly_avg.idxmax()

print("Peak month:", peak_month)

# calculate average electricity consumption for each hour
hourly_avg = df.groupby("hour")[electricity].mean()

print("Hourly average electricity consumption:")
print(hourly_avg)

# identify the hour with the highest average consumption
peak_hour = hourly_avg.idxmax()

print("Peak hour:", peak_hour)

#  month/hour - average kwh per 15-minute interval (output)

# visualizing the data ----->

# marker="o" adds a dot at each data point
monthly_avg.plot(kind="line", marker="o")

#  visualize monthly electricity consumption patterns
plt.title("Average Electricity Consumption by Month")
plt.xlabel("Month")
plt.ylabel("Average Electricity Consumption (kWh/15 min)")
plt.xticks(range(1, 13))
plt.grid(True)
plt.tight_layout()
plt.show()


#  visualize hourly electricity consumption patterns
hourly_avg.plot(kind="line", marker="o")
plt.title("Average Electricity Consumption by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Average Electricity Consumption (kWh/15 min)")
plt.xticks(range(0, 24))
plt.grid(True)
plt.tight_layout()
plt.show()

#  we can also quantify losses during power outages this way

#  cd "/Users/liz/Documents/EECS_183/energy research"
#  python analyze_energy_resStock_peak.py
