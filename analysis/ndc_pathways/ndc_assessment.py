"""NDC assessment of the student AFOLU pathways (FABLE-Pakistan).

Reads a FABLE CSV run directory, compares every pathway with Current Trends
(the BAU proxy) against Pakistan's NDC shares, scores ag-system co-benefits and
trade-offs, and

  * writes ndc_assessment.csv / .xlsx next to this script, and
  * appends an ``NDC__Assessment`` table (and ``NDC__Levers``) to bundle.json
    so the explorer shows it under "Workbook tables".

    python analysis/ndc_pathways/ndc_assessment.py exports/all_pathways_run_X \
        --bundle analysis/ndc_pathways/bundle/bundle.json

NDC benchmarks (economy-wide shares applied to AFOLU, as in class):
  2021 updated NDC: -50% vs BAU by 2030, of which 15% unconditional.
  NDC 3.0 (2025):   -50% vs BAU by 2035, of which 17% unconditional.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "Current Trends"

UNCOND_2021, UNCOND_30 = 0.15, 0.17
COND = 0.50

# NDC-linked instruments: lever -> (CT value, label)
NDC_INSTRUMENTS = {
    "Land": ("FreeExpansion", "No deforestation / land-expansion limit"),
    "Afforestation": ("NoAffor", "Afforestation programme"),
    "ProtectedAreas": ("NoChange", "Protected-area expansion"),
    "S23": ("NoGrowth", "Rice AWD (methane)"),
    "Livestock": ("BAUGrowth", "Livestock productivity"),
    "LivestockDensity": ("NoGrowth", "Ruminant density"),
    "Crop": ("LowGrowth", "Crop productivity"),
    "AgPractice": ("NoChange", "Agroecological practice"),
    "PostHarvestLoss": ("NoChange", "Post-harvest loss"),
    "Foodloss": ("Current", "Food waste"),
    "IrrArea": ("LowGrowth", "Irrigated area"),
    "Diet": ("NoChange", "Diet shift"),
}


def _t(run: Path, name: str) -> pd.DataFrame:
    f = run / "combined_tables" / f"{name}__all_pathways.csv"
    return pd.read_csv(f) if f.exists() else pd.DataFrame()


def _year_col(df):
    return "Year" if "Year" in df.columns else "YEAR"


def _at(df, col, year, extra=None):
    if df.empty or col not in df.columns:
        return pd.Series(dtype=float)
    d = df[df[_year_col(df)] == year]
    if extra is not None:
        d = extra(d)
    return d.groupby("RunPathway")[col].sum(min_count=1)


def student_meta() -> pd.DataFrame:
    wb = openpyxl.load_workbook(ROOT / "FABLE_NDC_Pathway_Selection.xlsx", data_only=True)
    sel, ev = wb["Pathway_Selection"], wb["Evaluation"]
    rows = {}
    for r in range(6, 21):
        n = sel[f"A{r}"].value
        if n:
            rows[n] = dict(Members=sel[f"B{r}"].value, RowStatus=sel[f"D{r}"].value,
                           Reported2030=sel[f"U{r}"].value, Reported2050=sel[f"V{r}"].value,
                           StudentNotes=sel[f"Y{r}"].value)
    for r in range(9, 23):
        n = ev[f"A{r}"].value
        if n in rows:
            rows[n].update(Strengths=ev[f"K{r}"].value, Mistakes=ev[f"L{r}"].value)
    return pd.DataFrame.from_dict(rows, orient="index")


def assess(run: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    ghg = _t(run, "GHG__ResultsGHG")
    if "GWP_Scen" in ghg.columns and (ghg.GWP_Scen == "AR6").any():
        ghg = ghg[ghg.GWP_Scen == "AR6"]
    food = _t(run, "FOOD__Total_results_diets")
    land = _t(run, "LAND__ResultsLand")
    water = _t(run, "WATER__ResultsWater")
    trade = _t(run, "TRADE__TotalResultsTrade")
    bio = _t(run, "BIODIVERSITY__ResultsBioScore")
    nit = _t(run, "N_and_P__ResultsNitrogen")
    levers = pd.read_csv(run / "pathway_levers.csv") if (run / "pathway_levers.csv").exists() else None

    food_tot = (lambda d: d[d["PROD_GROUP"].astype(str).str.lower().isin(["total", "all"])]
                if "PROD_GROUP" in d.columns and d["PROD_GROUP"].astype(str).str.lower().isin(["total", "all"]).any()
                else d)

    out = pd.DataFrame(index=sorted(ghg.RunPathway.unique()))
    for y in (2020, 2030, 2035, 2050):
        out[f"AFOLU_{y}"] = _at(ghg, "TotalCO2e", y)
    out["LiveCH4_2050"] = _at(ghg, "LiveCH4", 2050)
    out["CropN2O_2050"] = _at(ghg, "CropN2O", 2050)
    out["CropCH4_2050"] = _at(ghg, "CropCH4", 2050)
    out["LandCO2_2050"] = _at(ghg, "LandCO2", 2050)
    out["Seq_2050"] = _at(ghg, "LandSeqAffor", 2050) + _at(ghg, "LandSeqReg", 2050).fillna(0)
    if not food.empty:
        yc = _year_col(food)
        f = food_tot(food)
        for c, n in [("kcal_feas", "kcal_2050"), ("prot_feas", "protein_2050"), ("PoU", "PoU_2050")]:
            if c in f.columns:
                out[n] = f[f[yc] == 2050].groupby("RunPathway")[c].mean()
    out["Cropland_2050"] = _at(land, "Cropland", 2050)
    out["Forest_2050"] = _at(land, "Forest", 2050)
    out["NewForest_2050"] = _at(land, "NewForest", 2050)
    out["Pasture_2050"] = _at(land, "Pasture", 2050)
    w20, w50 = _at(water, "CalcIrrWithdrawals", 2020), _at(water, "CalcIrrWithdrawals", 2050)
    out["IrrWater_2050"] = w50
    out["IrrWater_chg_vs2020"] = w50 / w20 - 1
    out["TradeBal_2050"] = _at(trade, "TradeBalanceFeas_usd", 2050)
    out["BioScore_2050"] = _at(bio, "MeanBioScore", 2050)
    out["Nsynth_2050"] = _at(nit, "CalcNsynth", 2050)

    ct = out.loc[BASE]
    for y in (2030, 2035, 2050):
        out[f"dAFOLU_{y}_vsCT"] = out[f"AFOLU_{y}"] / ct[f"AFOLU_{y}"] - 1
    d30 = -out["dAFOLU_2030_vsCT"]
    d35 = -out["dAFOLU_2035_vsCT"]
    d50 = -out["dAFOLU_2050_vsCT"]
    out["Meets_2030_uncond15"] = d30 >= UNCOND_2021
    out["Meets_2035_uncond17"] = d35 >= UNCOND_30
    out["Share_of_50pct_2030"] = (d30 / COND).clip(lower=0)
    out["Share_of_50pct_2035"] = (d35 / COND).clip(lower=0)
    out["NDC_gap_2030_Mt"] = out["AFOLU_2030"] - ct["AFOLU_2030"] * (1 - UNCOND_2021)
    out["NDC_gap_2035_Mt"] = out["AFOLU_2035"] - ct["AFOLU_2035"] * (1 - UNCOND_30)

    def band(x):
        if x >= COND:
            return "Conditional (≥50%)"
        if x >= UNCOND_30:
            return "Unconditional NDC 3.0 (≥17%)"
        if x >= UNCOND_2021:
            return "Unconditional 2021 (≥15%)"
        if x > 0:
            return "Below NDC share"
        return "Above BAU"
    out["NDC_band_2030"] = d30.map(band)
    out["NDC_band_2035"] = d35.map(band)

    # trade-off flags vs CT
    out["dCropland_vsCT"] = out["Cropland_2050"] / ct["Cropland_2050"] - 1
    out["dForest_vsCT"] = out["Forest_2050"] / ct["Forest_2050"] - 1
    out["dIrrWater_vsCT"] = out["IrrWater_2050"] / ct["IrrWater_2050"] - 1
    if "PoU_2050" in out:
        out["dPoU_vsCT_pp"] = (out["PoU_2050"] - ct["PoU_2050"]) * (100 if ct["PoU_2050"] <= 1 else 1)
    flags = []
    for p, r in out.iterrows():
        f = []
        if r.get("dIrrWater_vsCT", 0) > 0.02:
            f.append(f"water +{r.dIrrWater_vsCT:.0%}")
        if r.get("dCropland_vsCT", 0) > 0.02:
            f.append(f"cropland +{r.dCropland_vsCT:.0%}")
        if r.get("dForest_vsCT", 0) < -0.02:
            f.append(f"forest {r.dForest_vsCT:.0%}")
        if r.get("dPoU_vsCT_pp", 0) > 0.5:
            f.append(f"undernourishment +{r.dPoU_vsCT_pp:.1f} pp")
        if r.get("dAFOLU_2050_vsCT", 0) > 0:
            f.append("2050 above BAU")
        flags.append("; ".join(f) or "none")
    out["Tradeoffs"] = flags

    # instruments used / ignored
    lv = pd.DataFrame()
    if levers is not None:
        lv = levers.set_index(levers.columns[0])
        used, ignored = [], []
        for p in out.index:
            u, ig = [], []
            for k, (ctv, lab) in NDC_INSTRUMENTS.items():
                if k not in lv.columns or p not in lv.index:
                    continue
                v = str(lv.at[p, k])
                (ig if v == ctv else u).append(lab if v == ctv else f"{lab}: {v}")
            used.append("; ".join(u))
            ignored.append("; ".join(ig))
        out["NDC_levers_used"], out["NDC_levers_ignored"] = used, ignored
        flags_art = []
        for p in out.index:
            a = []
            if p in lv.index and str(lv.at[p, "Livestock"]) == "MethReduc":
                a.append("MethReduc raises emissions in this workbook (artefact)")
            if p in lv.index and str(lv.at[p, "IrrArea"]) == "NoGrowth":
                a.append("NoGrowth irrigation raises emissions vs CT")
            flags_art.append("; ".join(a))
        out["Model_caveats"] = flags_art

    # composite ag-system score (0-100): NDC 40, food 20, water 15, land/forest 15, biodiversity 10
    def nrm(s, good_high=True):
        s = s.astype(float)
        if s.max() == s.min():
            return pd.Series(0.5, index=s.index)
        z = (s - s.min()) / (s.max() - s.min())
        return z if good_high else 1 - z
    score = 40 * (0.5 * d30.clip(0, COND) / COND + 0.5 * d50.clip(0, COND) / COND)
    if "PoU_2050" in out:
        score += 20 * nrm(out["PoU_2050"], good_high=False)
    elif "kcal_2050" in out:
        score += 20 * nrm(out["kcal_2050"])
    score += 15 * nrm(out["IrrWater_2050"], good_high=False)
    score += 15 * (0.5 * nrm(out["Forest_2050"]) + 0.5 * nrm(out["Cropland_2050"], good_high=False))
    score += 10 * nrm(out["BioScore_2050"])
    out["AgSystem_score"] = score.round(1)
    out["Rank"] = out["AgSystem_score"].rank(ascending=False, method="min").astype(int)

    meta = student_meta()
    out = out.join(meta, how="left")
    out["Reported_vs_model_2030"] = out["Reported2030"].astype(float) - out["AFOLU_2030"]
    out.index.name = "RunPathway"
    out = out.sort_values("Rank")
    return out, lv


def _table(key, sheet, name, df: pd.DataFrame) -> dict:
    df = df.reset_index()
    rows = []
    for rec in df.itertuples(index=False):
        row = []
        for v in rec:
            if isinstance(v, (bool, np.bool_)):
                row.append(bool(v))
            elif isinstance(v, (int, float, np.integer, np.floating)):
                row.append(None if not np.isfinite(v) else float(f"{float(v):.6g}"))
            else:
                row.append(None if v is None or (isinstance(v, float) and np.isnan(v)) else str(v))
        rows.append(row)
    num = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c]) and not pd.api.types.is_bool_dtype(df[c])]
    return dict(key=key, sheet=sheet, table=name, columns=list(map(str, df.columns)), rows=rows,
                pathway_col="RunPathway", year_col=None, dimension_cols=[], numeric_cols=num)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("--bundle", type=Path, default=HERE / "bundle" / "bundle.json")
    a = ap.parse_args()
    res, lv = assess(a.run_dir)
    res.to_csv(HERE / "ndc_assessment.csv")
    with pd.ExcelWriter(HERE / "ndc_assessment.xlsx") as xw:
        res.to_excel(xw, sheet_name="Assessment")
        if not lv.empty:
            lv.to_excel(xw, sheet_name="Levers")
    print(res[["AFOLU_2030", "dAFOLU_2030_vsCT", "dAFOLU_2035_vsCT", "dAFOLU_2050_vsCT",
               "NDC_band_2030", "AgSystem_score", "Rank", "Tradeoffs"]].to_string())
    if a.bundle.exists():
        b = json.loads(a.bundle.read_text())
        b["tables"] = [t for t in b["tables"] if t["sheet"] != "NDC"]
        b["tables"].append(_table("NDC__Assessment", "NDC", "Assessment", res))
        if not lv.empty:
            lvt = lv.copy()
            lvt.index.name = "RunPathway"
            b["tables"].append(_table("NDC__Levers", "NDC", "Levers", lvt))
        a.bundle.write_text(json.dumps(b, allow_nan=False, separators=(",", ":")))
        print(f"added NDC tables to {a.bundle}")


if __name__ == "__main__":
    main()
