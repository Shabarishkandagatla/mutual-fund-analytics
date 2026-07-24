# Data Quality Summary

## Dataset Overview
- Successfully loaded all 10 datasets.
- Successfully fetched live NAV data for 6 mutual fund schemes.

## Missing Values
- monthly_sip_inflows.csv contains missing values in `yoy_growth_pct`.
- Remaining datasets loaded successfully without major issues.

## Data Types
- Numeric columns are correctly identified.
- Date columns are currently stored as strings and can be converted to datetime in later stages.

## AMFI Validation
- All AMFI scheme codes from `fund_master.csv` were checked against `nav_history.csv`.
- Any missing scheme codes are reported by the validation script.