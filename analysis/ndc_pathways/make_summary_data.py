"""Data for the printed class summary (make_summary_docx.js reads summary_data.json)."""
import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_discussion_pack import C, ORDER  # noqa: E402  (per-pathway feedback text)

RUN = Path(sys.argv[1])
A = pd.read_csv(HERE / "ndc_assessment.csv", index_col=0)
LV = pd.read_csv(RUN / "pathway_levers.csv", index_col=0)
IDEAL = ["NDC_Ideal_LandCrops", "NDC_Ideal_Unconditional", "NDC_Ideal_TradeBalanced"]


def pct(x):
    return f"{x:+.1%}".replace("-", "−")


def short_band(s):
    return s


ct = A.loc["Current Trends"]
results = []
for p in ["Current Trends"] + IDEAL + ORDER:
    r = A.loc[p]
    results.append([p, f"{r.AFOLU_2030:.1f}", pct(r.dAFOLU_2030_vsCT), pct(r.dAFOLU_2035_vsCT),
                    pct(r.dAFOLU_2050_vsCT), r.NDC_band_2030 if p != "Current Trends" else "Baseline (BAU)",
                    r.NDC_band_2035 if p != "Current Trends" else "Baseline (BAU)",
                    f"{r.PoU_2050:.1f}%", r.Tradeoffs])

MEASURES = [("No deforestation", "Land"), ("Protected areas", "ProtectedAreas"), ("Tree planting", "Afforestation"),
            ("Livestock methane", "Livestock"), ("Stocking density", "LivestockDensity"), ("Crop yields", "Crop"),
            ("Farming practices", "AgPractice"), ("Rice methane (AWD)", "S23"), ("Irrigation", "IrrArea"),
            ("Post-harvest loss", "PostHarvestLoss"), ("Food waste", "Foodloss"), ("Diet", "Diet"), ("Imports", "Imports")]
ideal_levers = [[m, k, str(LV.at["Current Trends", k])] + [str(LV.at[p, k]) for p in IDEAL] for m, k in MEASURES]

u, t, lc = A.loc["NDC_Ideal_Unconditional"], A.loc["NDC_Ideal_TradeBalanced"], A.loc["NDC_Ideal_LandCrops"]
data = dict(
    subtitle="Climate-futures Discussion #12 · FABLE Calculator FABLEPAKUP51 · all pathways rerun on one clean Current Trends baseline · 1 December 2026",
    ndc_targets=[
        ["2021 Updated NDC", "50% cut in projected emissions", "BAU", "2030", "15%", "35% (with international finance)"],
        ["NDC 3.0 (2025)", "50% cut in projected emissions", "BAU", "2035", "17%", "33% (with international finance)"],
    ],
    bands=[
        ["Conditional (≥50%)", "Cut of 50% or more: the full NDC ambition, which needs international finance."],
        ["Unconditional NDC 3.0 (≥17%)", "Cut of 17% or more: meets the domestic share in NDC 3.0 (and the 15% in the 2021 NDC)."],
        ["Unconditional 2021 (≥15%)", "Cut of 15–17%: meets the 2021 NDC domestic share, not NDC 3.0."],
        ["Below NDC share", "Cut, but less than 15%."],
        ["Above BAU", "Emissions higher than Current Trends."],
    ],
    notes=[
        "Current Trends = BAU proxy: 205.31 Mt CO₂e in 2030, 244.63 Mt in 2050 (AR6 GWP). Every Δ in this handout is measured against it.",
        "The NDC shares are economy-wide; here they are applied to AFOLU emissions, as in class. The 2030 check uses the 2021 NDC year, the 2035 check uses NDC 3.0.",
        "'Not stated' lever settings in a group's post were run at the Current Trends value.",
        "Interactive version of every pathway: lums-wit.github.io/FABLE-explorer → Workbook tables → NDC → Assessment.",
    ],
    ct_points=[
        f"AFOLU emissions are flat to 2030 (209 Mt in 2020, {ct.AFOLU_2030:.0f} Mt in 2030) and then rise to {ct.AFOLU_2050:.0f} Mt by 2050 (+19%).",
        "Livestock dominates (~152 Mt; enteric and manure CH₄ = 133 Mt). Crops rise from 36 to 54 Mt: rice CH₄ nearly doubles (12.7 → 23.8 Mt) as rice area grows from 3.6 to 6.7 Mha. Land-use change grows from 15 to 38 Mt (deforestation 18 Mt, soil carbon 11 Mt).",
        "Land to 2050: forest falls from 4.0 to 1.5 Mha (−62%), cropland rises from 31.7 to 35.7 Mha, pasture stays near 4.8 Mha, urban area quadruples.",
        "The model covers 58 crops. Largest harvested area: 2020 wheat, rice, maize, sugarcane, peas; 2050 wheat, rice, sugarcane, maize, rapeseed. Model cotton area (0.6 Mha) is far below FAO (~2 Mha).",
        f"Food: about {ct.kcal_2050:.0f} kcal per person per day and {ct.PoU_2050:.0f}% undernourished in 2050.",
    ],
    formula_points=[
        "TotalCO2e = agricultural emissions (livestock + crops) + land-use CO₂.",
        "Livestock CH₄ = herd × (enteric CH₄ per head + manure CH₄ per head). The per-head factors stay at 2020 FAO values, so only herd size can change. Herd = production ÷ productivity per animal: livestock productivity (S7) and demand (diet, exports) are the only things that move it.",
        "Crop N₂O = synthetic fertiliser N + manure N on soils + crop residues + energy, each scaling with crop production and area (crop yields, diet, trade). Farming practice (S21) acts on soil carbon, not on N₂O.",
    ],
    results_intro="Shading follows the 2035 NDC check. 'Undernourished' is the prevalence of undernourishment in 2050 (Current Trends 38.1%).",
    results=results,
    ideal_names=["NDC_Ideal_LandCrops", "NDC_Ideal_Unconditional", "NDC_Ideal_TradeBalanced"],
    ideal_intro=("Built from single-lever tests: keep every lever that cuts emissions without hurting food, water, land or trade, "
                 "and drop the ones that do. Cells that differ from the Current Trends column are the changes. NDC_Ideal_LandCrops gives the same result as the class consensus (NDC_CLASS)."),
    ideal_levers=ideal_levers,
    ideal_points=[
        f"NDC_Ideal_LandCrops: {pct(lc.dAFOLU_2030_vsCT)} in 2030, {pct(lc.dAFOLU_2035_vsCT)} in 2035. Land, crop, rice and loss measures alone fall short of the 15–17% share: without livestock, the NDC is out of reach.",
        f"NDC_Ideal_Unconditional: adds HighGrowth livestock productivity. {pct(u.dAFOLU_2030_vsCT)} in 2030, {pct(u.dAFOLU_2035_vsCT)} in 2035, {pct(u.dAFOLU_2050_vsCT)} in 2050. Meets both unconditional shares and passes the 50% mark by 2050, with less irrigation water ({pct(u.dIrrWater_vsCT)}), less cropland ({pct(u.dCropland_vsCT)}) and more forest than Current Trends.",
        f"NDC_Ideal_TradeBalanced: adds higher imports (I3). Keeps the NDC cut ({pct(t.dAFOLU_2030_vsCT)} in 2030) and cuts the agri-food trade deficit by about 60% vs Current Trends.",
        "None of the three reaches the 50% conditional cut by 2030 or 2035. In this model the only levers that go further are halting all cropland expansion (undernourishment +27 percentage points) or a diet shift, so the conditional target is a food-security question as much as a finance one.",
        "None of the NDC levers lowers undernourishment (stays ~38%). The only lever that does is a richer diet (FatDiet: 10% undernourished), and it pushes 2030 emissions 10% above Current Trends.",
    ],
    lessons=[
        "Livestock productivity is the decisive lever: all three student pathways that clear the unconditional share (AU, HEHM, KK) use HighGrowth livestock. Groups that kept livestock at BAU could not get past about −10% in 2030.",
        "Crop productivity (HighGrowth) cuts emissions and also saves water and cropland; MiddleGrowth leaves cropland 9% and irrigation water 17% above Current Trends.",
        "Rice AWD at HighGrowth is worth about −12 Mt by 2050 and was often left off.",
        "Diet and irrigation were rarely tested. Diet shifts (EAT-Lancet) cut land and water but raise undernourishment; irrigation NoGrowth raises emissions.",
    ],
    caveats=[
        "MethReduc (S7) is broken: the livestock productivity table has no MethReduc rows, so productivity falls toward zero, herds grow and livestock CH₄ rises by about 37–50 Mt. Use HighGrowth instead.",
        "No lever changes methane per animal (feed additives, breeding, manure management), so methane-targeted NDC measures cannot be represented.",
        "10bn Tree Tsunami, Net-Zero afforestation and both protected-area options have no effect on emissions in this workbook; Bonn Challenge is small (−3 Mt by 2050).",
        "Food waste (S4) changes demand but not AFOLU emissions, which is why NDC_ZS and NDC_AIWR give identical results.",
        "'Land: NoExpansion' gives the biggest single cut (−74 Mt by 2050) but raises undernourishment by 27 percentage points.",
    ],
    feedback=[[p, *C[p]] for p in ORDER],
    questions=[
        "Every pathway that meets the NDC relies on HighGrowth livestock productivity. Is that credible for Pakistan's smallholder herds, and what policy would deliver it?",
        "No pathway reaches the 50% conditional cut by 2030 without hurting food security. What should international finance pay for?",
        "Undernourishment stays near 38% in every NDC pathway. Should Pakistan's AFOLU NDC carry a food-security safeguard?",
        "FABLE cannot represent methane per animal. What would you add to the model to represent the livestock measures in the NDC?",
    ],
)
(HERE / "summary_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("wrote summary_data.json")
