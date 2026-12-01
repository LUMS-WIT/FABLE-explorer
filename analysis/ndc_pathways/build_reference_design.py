"""Design for the reference NDC pathway search (assignment, Discussion #12).

Rows:
  * Current Trends
  * SL_*  single-lever changes on CT for every option in the assignment table
          (+ rice AWD, an NDC rice measure)
  * NDC_* combined candidates: an NDC core (no deforestation, protected areas,
          post-harvest + food loss reduced) crossed with the levers whose
          choice is open (afforestation, practice, livestock, crops, AWD,
          density, land rule, diet)

BaseYear, GWP, Price, GDP, Population and ClimateChange stay at CT.
"""
import itertools
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
CT = dict(PATHWAY="Current Trends", BaseYear="2020", GDP="SSP2", Population="SSP2",
          Diet="NoChange", Foodloss="Current", Imports="I2", Exports="E2",
          Livestock="BAUGrowth", Crop="LowGrowth", Land="FreeExpansion",
          Afforestation="NoAffor", LivestockDensity="NoGrowth", FixTrade="No",
          PopActivity="Middle", ClimateChange="rcp6p0_hadgem2-es_n_GEPIC",
          ProtectedAreas="NoChange", PostHarvestLoss="NoChange", Biofuel="NoChange",
          Price="CurrentDollars", GWP="AR6", UrbanArea="CurrentTrend",
          AgPractice="NoChange", IrrArea="LowGrowth", S23="NoGrowth")

SINGLES = {
    "Afforestation": ["10billiontsunami", "BonnChallenge", "Net-Zero"],
    "ProtectedAreas": ["NDC", "PAExpansion"],
    "Land": ["NoDefor2030", "NoExpansion"],
    "Livestock": ["MethReduc", "LowGrowth", "HighGrowth"],
    "LivestockDensity": ["BAUGrowth", "HighGrowth"],
    "Crop": ["MiddleGrowth", "HighGrowth"],
    "AgPractice": ["Reduce_till", "Cover_crops", "Diversified", "Organic", "Mixed",
                   "Cultivar_mix", "Embed_nat"],
    "IrrArea": ["NoGrowth", "HighGrowth"],
    "Foodloss": ["Reduced"],
    "PostHarvestLoss": ["Reduced"],
    "Diet": ["EATLancetAverage"],
    "S23": ["LowGrowth", "MedGrowth", "HighGrowth"],
}

rows = [dict(CT)]
for lever, opts in SINGLES.items():
    for o in opts:
        rows.append(dict(CT, PATHWAY=f"SL_{lever}_{o}", **{lever: o}))

CORE = dict(ProtectedAreas="NDC", PostHarvestLoss="Reduced", Foodloss="Reduced")
GRID = {
    "Afforestation": ["10billiontsunami", "BonnChallenge", "Net-Zero"],
    "AgPractice": ["Mixed", "Reduce_till", "Cover_crops"],
    "Livestock": ["LowGrowth", "HighGrowth"],
    "Crop": ["MiddleGrowth", "HighGrowth"],
    "S23": ["MedGrowth", "HighGrowth"],
    "Land": ["NoDefor2030", "NoExpansion"],
}
keys = list(GRID)
i = 0
for combo in itertools.product(*(GRID[k] for k in keys)):
    i += 1
    rows.append(dict(CT, PATHWAY=f"NDC_C{i:03d}", **CORE, **dict(zip(keys, combo))))
# variants on density and diet for the most ambitious core settings
for dens in ["BAUGrowth", "HighGrowth"]:
    for aff in ["BonnChallenge", "Net-Zero"]:
        i += 1
        rows.append(dict(CT, PATHWAY=f"NDC_C{i:03d}", **CORE, Afforestation=aff, AgPractice="Mixed",
                         Livestock="HighGrowth", Crop="HighGrowth", S23="HighGrowth",
                         Land="NoDefor2030", LivestockDensity=dens))
for aff in ["BonnChallenge", "Net-Zero"]:
    i += 1
    rows.append(dict(CT, PATHWAY=f"NDC_C{i:03d}", **CORE, Afforestation=aff, AgPractice="Mixed",
                     Livestock="HighGrowth", Crop="HighGrowth", S23="HighGrowth",
                     Land="NoDefor2030", Diet="EATLancetAverage"))

df = pd.DataFrame(rows)
df.to_csv(HERE / "design_reference.csv", index=False)
print(len(df), "pathways")
