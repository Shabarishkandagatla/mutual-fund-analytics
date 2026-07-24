import requests
import pandas as pd
import os

# Save location
SAVE_PATH = "data/raw"

# Scheme codes
schemes = {
    "HDFC_Top100": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

os.makedirs(SAVE_PATH, exist_ok=True)

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        df = pd.DataFrame(data["data"])

        file_name = f"{SAVE_PATH}/{name}_live_nav.csv"
        df.to_csv(file_name, index=False)

        print(f"✅ {name} saved successfully ({len(df)} records)")

    except Exception as e:
        print(f"❌ Error fetching {name}: {e}")

print("\nAll done!")
