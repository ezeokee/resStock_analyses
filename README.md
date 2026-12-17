# resStock_analyses
This analysis examines electricity consumption across household appliances in five residential building types in Michigan using publicly available ResStock data.

Libraries:
- Pandas is used to extract and calculate total electricity consumption (kWh) for six household appliances: dishwashers, clothes washers, clothes dryers, refrigerators, televisions, and ranges/ovens.
- Matplotlib is used to generate bar charts comparing appliance electricity consumption within each residential building type.

Data Source:
- ResStock datasets: up00-mi-single-family_detached.csv, up00-mi-single-family_attached.csv, up00-mi-multi-family_with_5plus_units.csv, up00-mi-multi-family_with_2_-_4_units.csv, and up00-mi-mobile_home.csv.
- Direct link: https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fresstock_amy2018_release_1%2Ftimeseries_aggregates%2Fby_state%2Fupgrade%3D0%2Fstate%3DMI%2F&limit=50

<img width="640" height="480" alt="single family detached home appliances" src="https://github.com/user-attachments/assets/6602bca1-56ac-464a-bd6a-4a6a40acebfb" />
<img width="640" height="480" alt="single family attached home appliances" src="https://github.com/user-attachments/assets/aadb497f-c3d3-4f23-acfb-a29fd73b5667" />
<img width="640" height="480" alt="multi family home 5 plus units appliances" src="https://github.com/user-attachments/assets/12ade266-3895-4de4-b488-d9ebe1a33800" />
<img width="640" height="480" alt="multi-family home 2-4 units appliances" src="https://github.com/user-attachments/assets/a9c2e326-6524-4bac-9364-b29f4ddf0bda" />
<img width="640" height="480" alt="mobile home appliances" src="https://github.com/user-attachments/assets/256ee6b1-a6d0-441a-8567-f4f1b050350c" />


Key Findings:
- Refrigerators and televisions consume the most electricity across all five residential building types.
- Washers consistently consume the least electricity.
- Single-family detached homes have the highest total appliance electricity consumption.
