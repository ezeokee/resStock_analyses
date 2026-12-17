import pandas as pd
import matplotlib.pyplot as plt

# resStock datasets for five residential building types in MI
files = [
    "up00-mi-mobile_home.csv",
    "up00-mi-multi-family_with_2_-_4_units.csv",
    "up00-mi-multi-family_with_5plus_units.csv",
    "up00-mi-single-family_attached.csv",
    "up00-mi-single-family_detached.csv"
]

# building type corresponding to each dataset
building_types = [
    "Mobile Homes",
    "Multifamily Homes (2–4 Units)",
    "Multifamily Homes (5+ Units)",
    "Single-Family Attached Homes",
    "Single-Family Detached Homes"
]

# read each file and store in dfs (list)
dfs = [pd.read_csv(file) for file in files]

# store appliance electricity column names
electricity_only = set()

# analyze electricity consumption for each building type
for i, df in enumerate(dfs):
    print(files[i])
    # estimated number of residential units represented by models
    print("Units:", df['units_represented'].iloc[0])
    # number of individual models used to simulate energy consumption
    print("Models:", df['models_used'].iloc[0])

    appliance_keywords = [
        'refrigerator',
        'dishwasher',
        'oven',
        'clothes',
        'television'
    ]
    print()
    # identify appliance electricity columns across the datasets
    for col in df.columns:
        # check if column name contains appliance keyword
        if any(keyword in col.lower() for keyword in appliance_keywords):
            # retain only columns associated w/ electricity
            if 'electricity' in col:
                electricity_only.add(col)

    # display relevant columns
    print(electricity_only)
    print()

    # calculate total electricity consumption (kWh) for each appliance
    # by summing consumptions across all 15-minute intervals
    dishwasher_sum = df[
        'out.electricity.dishwasher.energy_consumption..kwh'
    ].sum()
    washer_sum = df[
        'out.electricity.clothes_washer.energy_consumption..kwh'
    ].sum()
    dryer_sum = df[
        'out.electricity.clothes_dryer.energy_consumption..kwh'
    ].sum()
    fridge_sum = df[
        'out.electricity.refrigerator.energy_consumption..kwh'
    ].sum()
    television_sum = df[
        'out.electricity.television.energy_consumption..kwh'
    ].sum()
    oven_sum = df[
        'out.electricity.range_oven.energy_consumption..kwh'
    ].sum()

    # display total electricity consumption for each appliance
    print("Dishwasher:", dishwasher_sum)
    print("Clothes washer:", washer_sum)
    print("Clothes dryer:", dryer_sum)
    print("Refrigerator:", fridge_sum)
    print("Television:", television_sum)
    print("Range/oven:", oven_sum)
    print()

    appliances = [
        'Dishwasher',
        'Clothes washer',
        'Clothes dryer',
        'Refrigerator',
        'Television',
        'Range/oven'
    ]
    consumption = [
        dishwasher_sum, washer_sum, dryer_sum,
        fridge_sum, television_sum, oven_sum
    ]

    #  generate a bar chart comparing appliance electricity consumption
    #  for the current residential building type
    plt.bar(appliances, consumption)
    plt.xlabel('Appliances')
    plt.ylabel('Electricity Consumption (kWh)')
    plt.title(building_types[i])
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

