# resStock_analyses

## Average Residential Electricity Consumption
This analysis examines patterns in electricity consumption for single-family detached homes in Michigan using publicly available ResStock data.

Libraries:
- Pandas is used to convert timestamps to datetime objects, calculate average electricity consumption by month and hour of day, and identify periods of peak demand.
- Matplotlib is used to generate line graphs illustrating monthly and hourly variations in electricity consumption.

Data Source:
- ResStock dataset: up00-mi-single-family_detached.csv
- Direct link: https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fresstock_amy2018_release_1%2Ftimeseries_aggregates%2Fby_state%2Fupgrade%3D0%2Fstate%3DMI%2F&limit=50

## Key Findings:
- January had the highest average electricity consumption.
- Average electricity consumption peaked at 7:00 PM.

<img width="640" height="480" alt="average energy consumption by month" src="https://github.com/user-attachments/assets/0388f858-6b78-44e2-b330-da737b7b3a15" />

<img width="640" height="480" alt="average energy consumption by hour" src="https://github.com/user-attachments/assets/9f259ab2-3afd-4fda-a46e-949c1aca55ae" />

