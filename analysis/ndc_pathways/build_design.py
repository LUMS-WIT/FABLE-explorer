"""Build a FABLE pathway design from FABLE_NDC_Pathway_Selection.xlsx.

Rows: Current Trends (baseline), every student NDC pathway, the class
consensus, and single-lever runs (one NDC lever on top of Current Trends) so
combined effects can be decomposed.

'not stated' -> Current Trends value. 'MedGrowth' for AWD (S23)
is a valid AWD option (AWD_scen table) and is kept as posted.
"""
from pathlib import Path
import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SEL = ROOT / "FABLE_NDC_Pathway_Selection.xlsx"
OUT = Path(__file__).with_name("design_ndc.csv")
MAPLOG = Path(__file__).with_name("design_mapping_notes.csv")

CT = dict(PATHWAY="Current Trends", BaseYear="2020", GDP="SSP2", Population="SSP2",
          Diet="NoChange", Foodloss="Current", Imports="I2", Exports="E2",
          Livestock="BAUGrowth", Crop="LowGrowth", Land="FreeExpansion",
          Afforestation="NoAffor", LivestockDensity="NoGrowth", FixTrade="No",
          PopActivity="Middle", ClimateChange="rcp6p0_hadgem2-es_n_GEPIC",
          ProtectedAreas="NoChange", PostHarvestLoss="NoChange", Biofuel="NoChange",
          Price="CurrentDollars", GWP="AR6", UrbanArea="CurrentTrend",
          AgPractice="NoChange", IrrArea="LowGrowth", S23="NoGrowth")

# sheet column (E..T) -> design lever key
COLS = {"E": "Diet", "F": "Foodloss", "G": "Imports", "H": "Exports", "I": "Livestock",
        "J": "Crop", "K": "Land", "L": "Afforestation", "M": "LivestockDensity",
        "N": "FixTrade", "O": "ProtectedAreas", "P": "PostHarvestLoss", "Q": "UrbanArea",
        "R": "AgPractice", "S": "IrrArea", "T": "S23"}
VALUE_MAP = {"No (CT)": "No", "CT": "CurrentTrend"}
LEGAL_FIX = {}

ws = openpyxl.load_workbook(SEL, data_only=True)["Pathway_Selection"]
rows, notes = [dict(CT)], []
for r in range(6, 21):
    name = ws[f"A{r}"].value
    if not name:
        continue
    row = dict(CT, PATHWAY=name)
    for col, key in COLS.items():
        v = ws[f"{col}{r}"].value
        v = None if v is None else str(v).strip()
        if v in (None, "", "not stated"):
            notes.append((name, key, v or "blank", CT[key], "not stated -> CT"))
            continue
        v = VALUE_MAP.get(v, v)
        if (key, v) in LEGAL_FIX:
            notes.append((name, key, v, LEGAL_FIX[(key, v)], "option absent in workbook"))
            v = LEGAL_FIX[(key, v)]
        row[key] = v
    rows.append(row)

# single-lever decomposition on top of CT (off: run only the NDC pathways)
INCLUDE_SINGLES = False
SINGLES = [("Diet", "EATLancetAverage"), ("Foodloss", "Reduced"),
           ("Livestock", "HighGrowth"), ("Livestock", "MethReduc"),
           ("Crop", "MiddleGrowth"), ("Crop", "HighGrowth"),
           ("Land", "NoDefor2030"), ("Afforestation", "BonnChallenge"),
           ("Afforestation", "10billiontsunami"), ("LivestockDensity", "BAUGrowth"),
           ("ProtectedAreas", "NDC"), ("ProtectedAreas", "PAExpansion"),
           ("PostHarvestLoss", "Reduced"), ("AgPractice", "Mixed"),
           ("AgPractice", "Diversified"), ("AgPractice", "Reduce_till"),
           ("AgPractice", "Organic"), ("IrrArea", "NoGrowth"), ("IrrArea", "HighGrowth"),
           ("S23", "LowGrowth"), ("S23", "HighGrowth"),
           ("Imports", "I3"), ("Exports", "E3")]
for key, val in (SINGLES if INCLUDE_SINGLES else []):
    rows.append(dict(CT, PATHWAY=f"SL_{key}_{val}", **{key: val}))

df = pd.DataFrame(rows)
df.to_csv(OUT, index=False)
pd.DataFrame(notes, columns=["pathway", "lever", "posted", "used", "reason"]).to_csv(MAPLOG, index=False)
print(f"wrote {OUT} ({len(df)} pathways); {len(notes)} substitutions -> {MAPLOG.name}")
