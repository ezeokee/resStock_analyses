import pandas as pd
import matplotlib.pyplot as plt

#  read resStock data into data frame
df = pd.read_csv("up00-mi-single-family_detached.csv")

electricity = "out.electricity.total.energy_consumption..kwh"

#  convert from string to datetime objects
df["timestamp"] = pd.to_datetime(df["timestamp"])

# extract the month (1 through 12) from each timestamp
df["month"] = df["timestamp"].dt.month

# extract the hour (0 through 23) from each timestamp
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

# display hourly averages
print("Hourly average electricity consumption:")
print(hourly_avg)

# identify the hour with the highest average consumption
peak_hour = hourly_avg.idxmax()

print("Peak hour:", peak_hour)

#  month/hour - average kwh per 15-minute interval (output)

# visualizing the data ----->

# marker="o" adds a dot at each data point
monthly_avg.plot(kind="line", marker="o")

# Add a title and axis labels
plt.title("Average Electricity Consumption by Month")
plt.xlabel("Month")
plt.ylabel("Average Electricity Consumption (kWh/15 min)")

# Display all 12 months on the x-axis
plt.xticks(range(1, 13))

# Add gridlines to make the graph easier to read
plt.grid(True)

# Adjust spacing and display the graph
plt.tight_layout()
plt.show()


# Create a line graph of average hourly electricity consumption
hourly_avg.plot(kind="line", marker="o")

# Add a title and axis labels
plt.title("Average Electricity Consumption by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Average Electricity Consumption (kWh/15 min)")

# Display all 24 hours on the x-axis
plt.xticks(range(0, 24))

# Add gridlines
plt.grid(True)

# Adjust spacing and display the graph
plt.tight_layout()
plt.show()

#  we can quantify losses this way
#  cd "/Users/liz/Documents/EECS_183/energy research"
#  python analyze_energy_resStock_peak.py
