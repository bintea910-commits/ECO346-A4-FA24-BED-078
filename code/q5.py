
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load household data directly from course repository
base_url = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"

df = pd.read_csv(base_url + "pslm_hh_subset.csv")

# Calculate district remittance shares and household counts
results = []

for district, group in df.groupby("dist_code"):
    valid = group.dropna(subset=["hh_inc_remit_for", "hhweight"])

    receives = (valid["hh_inc_remit_for"] > 0).astype(int)

    share = (
        (receives * valid["hhweight"]).sum()
        / valid["hhweight"].sum()
    ) * 100

    results.append({
        "dist_code": district,
        "households": len(group),
        "remittance_share": share
    })

district_data = pd.DataFrame(results)

# Identify districts with fewer than 50 households
small_sample = district_data[district_data["households"] < 50]
large_sample = district_data[district_data["households"] >= 50]

# Create redesigned scatter plot
fig, ax = plt.subplots(figsize=(11, 7))

ax.scatter(
    large_sample["households"],
    large_sample["remittance_share"],
    label="50 or more households",
    alpha=0.7
)

ax.scatter(
    small_sample["households"],
    small_sample["remittance_share"],
    label="Fewer than 50 households",
    marker="x",
    s=70
)

ax.axvline(50, linestyle="--", linewidth=1, label="50-household threshold")

ax.set_title(
    "District Foreign Remittance Shares and Household Sample Sizes\n"
    "Source: PSLM 2019"
)
ax.set_xlabel("Number of surveyed households")
ax.set_ylabel("Weighted foreign remittance share (%)")

ax.legend()
ax.grid(alpha=0.25)

plt.tight_layout()

# Save figure
output_path = Path(__file__).resolve().parent.parent / "figures" / "Figure5_Redesigned.svg"
plt.savefig(output_path, format="svg", bbox_inches="tight")

print("Redesigned figure saved:", output_path)
print("Total districts:", len(district_data))
print("Districts with fewer than 50 households:", len(small_sample))

plt.show()
