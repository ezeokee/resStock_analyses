# resStock_analyses
This repository contains Python code that analyzes residential electricity consumption patterns across Michigan. These analyses were conducted as part of a larger research project focused on power grid reliability and resilience at the University of Michigan. 

ResStock data provides simulated residential energy consumption data at 15-minute intervals. 

Analyses:
- Average Residential Electricity Consumption: Identifies patterns in electricity consumption and periods of peak demand.
- Residential Appliance Electricity Consumption: Analyzes electricity consumption across household appliances to better understand their contribution to overall demand. 

The purpose of these analyses is to investigate how publicly available data can be used to reconstruct and model power distribution systems.  

## Local Housing-Stock Review

`01_data_review.ipynb` contains preliminary analyses of:

- Detroit parcel classifications and recorded uses for ZIP code 48228.
- SEMCOG building records and recorded dwelling-unit counts.
- Housing composition using building-record and dwelling-unit counts.
- The housing-type composition of selected Detroit ResStock models.

A key finding is that multifamily apartments account for 1.54% of
housing-containing SEMCOG building records but 14.78% of recorded
dwelling units in the selected ZIP-code data.

These datasets are analysed separately. Housing-category definitions,
area measurements, geographic compatibility, and demand-profile
assignment require further review. Recorded dwelling units do not
establish occupancy or resident counts.

The notebook requires pandas and Matplotlib, plus access to its source
CSV files. Raw datasets are not included, and local file paths must be
adjusted before running it on another computer.

Prepared by Koryn Parmenter with AI assistance. Documentation and
reproducibility review are ongoing.

### Data Sources and Selections

- **Detroit Parcels (Current):**
  [Dataset page](https://data.detroitmi.gov/datasets/3c784c118e5c4083b37038e9b38573df/about).
  The analysed export contains 19,085 records with ZIP Code = 48228.

- **SEMCOG Building Footprints, 2024:**
  [Dataset overview](https://gis.semcog.org/portal/home/item.html?id=c9bd1139cb15497084c328315a2c0c84).
  Records were selected using ZIPCODE = 48228 and no recorded
  demolition date. The housing-composition analysis includes
  18,649 records with positive housing-unit counts, containing
  22,395 recorded dwelling units.

  SEMCOG's Single-Family Housing category includes some duplexes
and is not equivalent to ResStock's Single-Family Detached category.
No recorded demolition date does not independently establish
present-day building existence.

- **Detroit ResStock model list:**
  Team-provided `detroit_all_resstock_models.csv`, containing
  1,501 unique models labeled MI, Detroit. Percentages describe
  model records, not measured local dwelling counts.
