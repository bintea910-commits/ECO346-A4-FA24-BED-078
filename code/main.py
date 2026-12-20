
import pandas as pd
import geopandas as gpd

# 1. Read household data directly from course repository
data_url = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/pslm_hh_subset.csv"
df = pd.read_csv(data_url)

# 2. Calculate district-level results
results = []

for district, group in df.groupby("dist_code"):
    n_households = len(group)

    valid = group.dropna(subset=["hh_inc_remit_for"])

    receives = (valid["hh_inc_remit_for"] > 0).astype(int)

    share = (
        (receives * valid["hhweight"]).sum()
        / valid["hhweight"].sum()
    ) * 100

    results.append({
        "dist_code": district,
        "n_households": n_households,
        "remittance_share": share
    })

district_results = pd.DataFrame(results)

# 3. Read Pakistan district map directly from course repository
map_url = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/geo/pak_districts_pslm2019.gpkg"

district_map = gpd.read_file(map_url)

print("Map shape:", district_map.shape)
print("\nMap CRS:", district_map.crs)

print("\nMap columns:")
print(district_map.columns.tolist())

print("\nMap dist_code data type:")
print(district_map["dist_code"].dtype)

print("\nResults dist_code data type:")
print(district_results["dist_code"].dtype)

# 4. Join using dist_code
district_map["dist_code"] = pd.to_numeric(
    district_map["dist_code"], errors="coerce"
)

joined = district_map.merge(
    district_results,
    on="dist_code",
    how="left",
    indicator=True
)

# 5. Report join results
print("\nJoin results:")
print(joined["_merge"].value_counts())

print("\nTotal map units:", len(district_map))

print(
    "Map units receiving a value:",
    joined["remittance_share"].notna().sum()
)

print(
    "Map units without a value:",
    joined["remittance_share"].isna().sum()
)

print("\nMap units without a value:")
print(
    joined.loc[
        joined["remittance_share"].isna(),
        ["dist_code"]
    ].to_string(index=False)
)
