import pandas as pd
import matplotlib.pyplot as plt

files = [
    "up00-mi-mobile_home.csv",
    "up00-mi-multi-family_with_2_-_4_units.csv",
    "up00-mi-multi-family_with_5plus_units.csv",
    "up00-mi-single-family_attached.csv",
    "up00-mi-single-family_detached.csv"
]

dfs = [pd.read_csv(file) for file in files]  # read each file and store in dfs

electricity_only = set()

for i, df in enumerate(dfs):
    print(files[i])
    print("Units:", df['units_represented'].iloc[0])
    print("Models:", df['models_used'].iloc[0])

    appliance_keywords = [
        'refrigerator',
        'dishwasher',
        'oven',
        'clothes',
        'television'
    ]
    print()

    for col in df.columns:  # loop thru each column in df
        if any(keyword in col.lower() for keyword in appliance_keywords):
            #  check if column name contains appliance keyword (loop)
            if 'electricity' in col:
                electricity_only.add(col)

    print(electricity_only)
    print()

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

    plt.bar(appliances, consumption)
    plt.xlabel('Appliances')
    plt.ylabel('Electricity Consumption (kWh)')
    plt.title(files[i])
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


#  cd "/Users/liz/Documents/EECS_183/energy research"
#  python analyze_energy_resStock.py
