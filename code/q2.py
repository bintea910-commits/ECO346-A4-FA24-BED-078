
import pandas as pd

# Load household data directly from course repository
url = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/pslm_hh_subset.csv"

df = pd.read_csv(url)

# Calculate weighted remittance share for each district
results = []

for dist_code, group in df.groupby("dist_code"):

    valid = group.dropna(subset=["hh_inc_remit_for", "hhweight"])

    if len(valid) == 0 or valid["hhweight"].sum() == 0:
        share = None
    else:
        receives = (valid["hh_inc_remit_for"] > 0).astype(int)
        share = (
            (receives * valid["hhweight"]).sum()
            / valid["hhweight"].sum()
        ) * 100

    results.append({
        "dist_code": dist_code,
        "remittance_share": share
    })

shares_df = pd.DataFrame(results).dropna(subset=["remittance_share"])

shares = shares_df["remittance_share"]

# Q2.1: Five-class quantile breaks
print("\nQUESTION 2.1 - Five-class Quantile Breaks")

breaks = shares.quantile([0, 0.2, 0.4, 0.6, 0.8, 1])

print("\nQuantile break values:")
print(breaks)

print("\nNumber of districts in each quantile class:")
classes = pd.qcut(shares, q=5, duplicates="drop")
print(classes.value_counts().sort_index())

print("\nNumber of zero-share districts:", (shares == 0).sum())
print("Number of districts:", len(shares))
print("Number of unique share values:", shares.nunique())

# QUESTION 2.2 - Own Classification and Fisher-Jenks Maps

import geopandas as gpd
import matplotlib.pyplot as plt
import mapclassify
import numpy as np
import os

# Load district map directly from course repository
map_url = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/geo/pak_districts_pslm2019.gpkg"

district_map = gpd.read_file(map_url)

# Join remittance shares with district map
mapped = district_map.merge(
    shares_df,
    on="dist_code",
    how="left"
)

# Mark districts with fewer than 50 households
household_counts = df.groupby("dist_code").size()
mapped["household_count"] = mapped["dist_code"].map(household_counts)
mapped["small_sample"] = mapped["household_count"] < 50

# Identify surveyed districts with valid shares
surveyed = mapped["remittance_share"].notna()
zero = surveyed & (mapped["remittance_share"] == 0)
positive = surveyed & (mapped["remittance_share"] > 0)

# Own classification:
# Class 1 = zero share
# Classes 2-5 = four quantile classes among positive shares
mapped["own_class"] = np.nan
mapped.loc[zero, "own_class"] = 1

positive_values = mapped.loc[positive, "remittance_share"]
positive_classes = pd.qcut(
    positive_values,
    q=4,
    labels=False,
    duplicates="drop"
)

mapped.loc[positive, "own_class"] = positive_classes + 2

# Fisher-Jenks classification on positive shares
mapped["fisher_class"] = np.nan

fj = mapclassify.FisherJenks(
mapped.loc[surveyed, "remittance_share"],
    k=5
)

mapped.loc[surveyed, "fisher_class"] = fj.yb + 1

print("\nQUESTION 2.2 - Classification Break Values")

print("\nOwn classification breaks:")
print("Zero-share class: 0")
print("Positive-share quantile breaks:")
print(positive_values.quantile([0, 0.25, 0.50, 0.75, 1]))

print("\nFisher-Jenks break values:")
print(fj.bins)

print("\nOwn classification district counts:")
print(mapped["own_class"].value_counts().sort_index())

print("\nFisher-Jenks district counts:")
print(mapped["fisher_class"].value_counts().sort_index())

print("\nDistricts with fewer than 50 households:")
print(mapped.loc[
    mapped["small_sample"],
    ["dist_code", "district", "household_count"]
])

# Final map styling and legends

from matplotlib.patches import Patch
from matplotlib.lines import Line2D

colors = ["#ffffcc", "#c2e699", "#78c679", "#31a354", "#006837"]

own_labels = [
    "1: 0% (zero)",
    "2: 0.518 - 1.983%",
    "3: 1.983 - 5.259%",
    "4: 5.259 - 11.798%",
    "5: 11.798 - 37.683%"
]

fisher_labels = [
    "1: 0 - 2.746%",
    "2: 2.746 - 8.390%",
    "3: 8.390 - 15.844%",
    "4: 15.844 - 25.892%",
    "5: 25.892 - 37.683%"
]

fig, axes = plt.subplots(1, 2, figsize=(17, 12))

for ax, column, title, labels in [
    (axes[0], "own_class", "Own Classification", own_labels),
    (axes[1], "fisher_class", "Fisher-Jenks Classification", fisher_labels)
]:

    mapped.plot(
        column=column,
        ax=ax,
        cmap="YlGn",
        categorical=True,
        legend=False,
        vmin=1,
        vmax=5,
        missing_kwds={"color": "lightgrey"},
        edgecolor="black",
        linewidth=0.25
    )

    # Highlight districts with fewer than 50 households
    small = mapped[mapped["small_sample"] & surveyed]

    small.boundary.plot(
        ax=ax,
        color="red",
        linewidth=1.2
    )

    # Label all seven unsurveyed areas
    no_data = mapped.loc[~surveyed]

    for _, area in no_data.iterrows():
        point = area.geometry.representative_point()

        ax.annotate(
            "Not surveyed",
            xy=(point.x, point.y),
            fontsize=5,
            ha="center",
            color="black"
        )

    # Classification legend with percentage units
    legend_handles = [
        Patch(facecolor=colors[i], edgecolor="black", label=labels[i])
        for i in range(5)
    ]

    legend_handles.append(
        Patch(
            facecolor="lightgrey",
            edgecolor="black",
            label="Not surveyed"
        )
    )

    legend_handles.append(
        Line2D(
            [0], [0],
            color="red",
            linewidth=1.5,
            label="<50 households"
        )
    )

    ax.legend(
        handles=legend_handles,
        title="Remittance share (%)",
        loc="lower left",
        fontsize=7,
        title_fontsize=8
    )

    ax.set_title(title, fontsize=13)
    ax.axis("off")

    ax.text(
        0.98, 0.02,
        "Projection: EPSG:4326\nSource: PSLM 2019",
        transform=ax.transAxes,
        fontsize=8, ha="right"
    )

fig.suptitle(
    "Foreign Remittances by District, PSLM 2019",
    fontsize=16
)

plt.tight_layout()

os.makedirs("figures", exist_ok=True)

plt.savefig(
    "figures/Figure2_Classification_Maps.svg",
    format="svg",
    bbox_inches="tight"
)

plt.show()

print("\nFinal Figure 2 saved successfully.")

