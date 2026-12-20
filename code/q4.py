
import pandas as pd

url = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/pslm_hh_subset.csv"

df = pd.read_csv(url)

# Focus district: Karachi Malir
district = df[df["dist_code"] == 309].copy()

# Exclude missing remittance values from share
valid = district.dropna(subset=["hh_inc_remit_for"])

receives = (valid["hh_inc_remit_for"] > 0).astype(int)

share = (
    (receives * valid["hhweight"]).sum()
    / valid["hhweight"].sum()
) * 100

# Fisher-Jenks class from Q2
fisher_breaks = [
    2.74636335,
    8.39023778,
    15.84430098,
    25.89184111,
    37.68326909
]

fisher_class = sum(share > b for b in fisher_breaks) + 1

print("QUESTION 4.1 - Karachi Malir")
print("District code:", 309)
print("Household count:", len(district))
print("Valid households for share:", len(valid))
print("Remittance share (%):", round(share, 4))
print("Fisher-Jenks class:", fisher_class)
