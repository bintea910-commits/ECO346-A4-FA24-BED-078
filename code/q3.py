
import pandas as pd
import geopandas as gpd

# Load household data directly from course repository
hh_url = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/pslm_hh_subset.csv"

df = pd.read_csv(hh_url)

# Load district map to obtain province information
map_url = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/geo/pak_districts_pslm2019.gpkg"

district_map = gpd.read_file(map_url)

# Get district-to-province mapping
province_lookup = (
    district_map[["dist_code", "pslm_prov"]]
    .dropna()
    .drop_duplicates(subset="dist_code")
)

# Merge province information with household data
df = df.merge(
    province_lookup,
    on="dist_code",
    how="left"
)

# Group Islamabad with Punjab
df["province_group"] = df["pslm_prov"].replace({
    "Islamabad": "Punjab"
})

# Calculate weighted provincial remittance shares
results = []

for province, group in df.groupby("province_group"):

    valid = group.dropna(
        subset=["hh_inc_remit_for", "hhweight"]
    )

    receives = (valid["hh_inc_remit_for"] > 0).astype(int)

    share = (
        (receives * valid["hhweight"]).sum()
        / valid["hhweight"].sum()
    ) * 100

    results.append({
        "Province": province,
        "Households": len(group),
        "Remittance Share (%)": share
    })

province_results = pd.DataFrame(results)

print("\nQUESTION 3.1 - Provincial Remittance Shares")
print(province_results.to_string(index=False))

print("\nNumber of provinces:", len(province_results))
print("\nProvince code mapping:")

print(
    district_map[
        ["pslm_prov", "province"]
    ]
    .drop_duplicates()
    .sort_values("pslm_prov")
    .to_string(index=False)
)

print("\nIslamabad district records:")

print(
    district_map.loc[
        district_map["province"].str.contains(
            "Islamabad", case=False, na=False
        ),
        ["dist_code", "district", "province", "pslm_prov"]
    ].to_string(index=False)
)

# QUESTION 3.2 - Province Map vs District Map

import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.cm import ScalarMappable

# Calculate district-level weighted shares
district_results = []

for dist_code, group in df.groupby("dist_code"):

    valid = group.dropna(
        subset=["hh_inc_remit_for", "hhweight"]
    )

    if len(valid) == 0 or valid["hhweight"].sum() == 0:
        share = float("nan")
    else:
        receives = (valid["hh_inc_remit_for"] > 0).astype(int)
        share = (
            (receives * valid["hhweight"]).sum()
            / valid["hhweight"].sum()
        ) * 100

    district_results.append({
        "dist_code": dist_code,
        "district_share": share
    })

district_shares = pd.DataFrame(district_results)

# Join district shares to map
district_map_plot = district_map.merge(
    district_shares,
    on="dist_code",
    how="left"
)

# Join province shares to map
province_results["pslm_prov"] = province_results["Province"].map({
    "1.0": 1.0,
    "2.0": 2.0,
    "3.0": 3.0,
    "4.0": 4.0
})

# Use numeric province codes from the verified grouping
province_results["pslm_prov"] = province_results["pslm_prov"].fillna(
    pd.to_numeric(province_results["Province"], errors="coerce")
)

province_map = district_map_plot.merge(
    province_results[["pslm_prov", "Remittance Share (%)"]],
    on="pslm_prov",
    how="left"
)
province_map = province_map.dissolve(by="pslm_prov", as_index=False, aggfunc="first")
# Common colour scale for both maps
vmin = 0
vmax = max(
    district_map_plot["district_share"].max(),
    province_results["Remittance Share (%)"].max()
)
vmax = 40
norm = mcolors.Normalize(vmin=vmin, vmax=vmax)
cmap = "YlGn"

fig, axes = plt.subplots(1, 2, figsize=(17, 12))

# District map
district_map_plot.plot(
    column="district_share",
    cmap=cmap,
    norm=norm,
    ax=axes[0],
    edgecolor="black",
    linewidth=0.25,
    missing_kwds={
        "color": "lightgrey",
        "label": "Not surveyed"
    }
)

axes[0].set_title("District Remittance Share")
axes[0].axis("off")

# Province map
province_map.plot(
    column="Remittance Share (%)",
    cmap=cmap,
    norm=norm,
    ax=axes[1],
    edgecolor="black",
    linewidth=0.5,
    missing_kwds={
        "color": "lightgrey",
        "label": "Not surveyed"
    }
)

axes[1].set_title("Province")
axes[1].axis("off")

# Shared colour bar
sm = ScalarMappable(norm=norm, cmap=cmap)
sm.set_array([])

cbar = fig.colorbar(
    sm,
    ax=axes,
    orientation="horizontal",
    fraction=0.035,
    pad=0.04
)

cbar.set_label("Households receiving foreign remittances (%)")

fig.suptitle(
    "Foreign Remittances: Province vs District, PSLM 2019",
    fontsize=15
)

for ax in axes:
    ax.text(
        0.02, 0.02,
        "Projection: EPSG:4326 | Source: PSLM 2019",
        transform=ax.transAxes,
        fontsize=8
    )

plt.tight_layout(rect=[0, 0, 1, 0.92])

plt.savefig(
    "figures/Figure3_Province_vs_District.svg",
    format="svg",
    bbox_inches="tight"
)

plt.show()

print("\nFigure 3 saved: figures/Figure3_Province_vs_District.svg")
