"""Public feedback pack for climate-futures Discussion #12 (NDC pathways).

Writes discussion_pack.md (paste into the thread) and discussion_pack.xlsx
(attach). Uses GitHub handles already public in the thread; no grades.
"""
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = ROOT / "exports" / "all_pathways_run_20261201_114922"

A = pd.read_csv(HERE / "ndc_assessment.csv", index_col=0)
LV = pd.read_csv(RUN / "pathway_levers.csv", index_col=0)
MAP = pd.read_csv(HERE / "design_mapping_notes.csv")
ws = openpyxl.load_workbook(ROOT / "FABLE_NDC_Pathway_Selection.xlsx", data_only=True)["Pathway_Selection"]
GH = {ws[f"A{r}"].value: ws[f"C{r}"].value for r in range(6, 21) if ws[f"A{r}"].value}

ORDER = ["NDC_HEHM", "NDC_KK", "NDC_AU", "NDC_ZS", "NDC_AIWR", "NDC_THH", "NDC_AA", "NDC_ZAM",
         "NDC_MISI", "NDC_AMHA", "NDC_ARZ", "NDC_TSAM", "NDC_HKYA", "NDC_RMI", "NDC_CLASS"]

LEVERS = [("Diet", "S3 Diet"), ("Foodloss", "S4 Food waste"), ("Imports", "S5 Imports"),
          ("Exports", "S6 Exports"), ("Livestock", "S7 Livestock productivity"),
          ("Crop", "S8 Crop productivity"), ("Land", "S9 Land expansion"),
          ("Afforestation", "S10 Afforestation"), ("LivestockDensity", "S11 Ruminant density"),
          ("FixTrade", "S12 Trade adjustment"), ("ProtectedAreas", "S15 Protected areas"),
          ("PostHarvestLoss", "S16 Post-harvest loss"), ("UrbanArea", "S20 Urban expansion"),
          ("AgPractice", "S21 Agricultural practice"), ("IrrArea", "S22 Irrigated area"),
          ("S23", "S23 AWD")]

C = {  # (worked, ignored / revisit, question)
    "NDC_HEHM": ("Clears the unconditional 2030 share (−19.6%) on the common baseline. HighGrowth livestock cuts livestock CH₄ from 133 to 85 Mt, the biggest single lever. Irrigation water falls 10% vs CT.",
                 "AWD left at NoGrowth, so rice CH₄ stays at 23 Mt; HighGrowth AWD would add roughly −12 Mt by 2050. The 2050 cut (−36%) is shallower than 2030 suggests.",
                 "Is HighGrowth livestock productivity (fewer animals per litre of milk) realistic for Pakistan's smallholder herds, and what would it take?"),
    "NDC_KK": ("Model run reaches −20.0% in 2030, above the unconditional share, using HighGrowth livestock and no deforestation.",
               "Exact settings were not posted; AWD, ruminant density, crop productivity and diet were filled with Current Trends values. Your reported 190 Mt differs from the model's 164 Mt, so the posted row and the run you did probably differ. HighGrowth irrigation raises blue water 10% above CT.",
               "Which lever settings did you actually use? Post the PATHWAYS row so the run can be reproduced."),
    "NDC_AU": ("No combined result was posted, but the model run of your row is the deepest cut in the class: −21.9% in 2030, −29% in 2035 and −53% in 2050, past the 50% conditional mark by 2050. It is the only row that combines HighGrowth livestock, HighGrowth crops and HighGrowth AWD.",
               "Diet left unchanged. The combined result was never checked against your single-lever table.",
               "Your single levers add to more than the combined cut. Which levers overlap, and why?"),
    "NDC_ZS": ("Clean, complete row; reproduces exactly (184.0 / 164.2 Mt). HighGrowth crops and HighGrowth AWD both pull in the right direction.",
               "Livestock left at BAUGrowth, so the largest source (livestock CH₄, 129 Mt in 2050) is untouched. That is why 2030 stays at −10.4%, below the 15–17% share.",
               "Which target should we compare against: the 2021 NDC (2030) or NDC 3.0 (2035)? Against NDC 3.0 you reach −14.7% in 2035."),
    "NDC_AIWR": ("Reproduces (184.0 / 164.2 Mt). The good question on why the combined cut is smaller than the sum of single levers.",
                 "Results identical to NDC_ZS: this is a model feature, not your error. The food-waste lever (S4) changes demand but not AFOLU emissions in this workbook. Livestock left at BAUGrowth.",
                 "If food-waste reduction does not lower emissions in FABLE, what does it buy for Pakistan (food security, land, water)?"),
    "NDC_THH": ("Complete row; reproduces (185.1 / 167.6 Mt). Clear breakdown of 2050 sources.",
                "Livestock left at BAUGrowth, so 2030 is −9.9%. 10bn Tree Tsunami and NDC protected areas show little or no effect in this workbook; check the scenario definitions before reading that as a policy result.",
                "How much forest area does the 10bn Tree Tsunami add by 2030 in the model, compared with the government's claimed area?"),
    "NDC_AA": ("Clean single-lever work; reproduces exactly (199.6 / 163.8 Mt). Correctly dropped MethReduc and flagged it as a possible bug (confirmed, see notes).",
               "2030 cut only −2.8%. MiddleGrowth crops leave cropland 9% and blue water 17% above CT; livestock at BAUGrowth.",
               "Why does a pathway with a −33% cut in 2050 do so little by 2030? What is slow in the model?"),
    "NDC_ZAM": ("Best trade-off reporting: blue water +16.5%, cropland moving into natural land, undernourishment near 38%. Model confirms these.",
                "2030 cut −2.3%. Food waste, diet and ruminant density were not stated (filled with CT). Livestock at BAUGrowth.",
                "Your per-animal methane question: the model has no per-animal CH₄ lever. What instrument would you add to the NDC?"),
    "NDC_MISI": ("Reported the irrigation water trade-off (+16.5%, confirmed). Raised the livestock methane target question.",
                 "AWD and trade settings were not stated (filled with CT); crop CH₄ is the highest in the class (31 Mt vs 23.8 CT) with AWD not set. 2030 cut −2.0%.",
                 "Should the next NDC carry a separate livestock methane target? What would it be in Mt?"),
    "NDC_AMHA": ("Only group to test diet and trade, and rightly treated them as supplementary. This row cuts irrigation water 29% and cropland 15% vs CT, the largest land and water savings in the class.",
                 "Model run (no results were posted): −8.5% in 2030. The EAT-Lancet diet lowers supply to 2,159 kcal and raises undernourishment from 38% to 41%. Trade adjustment and urban expansion were changed from CT without a reason.",
                 "Can a diet shift be part of an AFOLU NDC when a third of Pakistanis are already undernourished?"),
    "NDC_ARZ": ("Good source attribution (livestock CH₄ ≈ 64%, fertiliser N₂O ≈ 18%) and a well-posed enteric fermentation question.",
                "Only three levers set; the rest run at CT, so the model gives −6.5% in 2030 and −13% in 2050.",
                "Given your own attribution, which lever addresses the 64%?"),
    "NDC_TSAM": ("Asked the right question about cutting methane without hurting milk output.",
                 "MethReduc is broken in this workbook (see notes) and NoGrowth irrigation raises emissions. The model run gives only −4.5% in 2030 and −3% in 2050. With HighGrowth livestock instead, this row would be much deeper.",
                 "Rerun with HighGrowth livestock and LowGrowth irrigation. How far does it move?"),
    "NDC_HKYA": ("Ambitious framing and a good smallholder finance question.",
                 "On the common Current Trends baseline (205.3 / 244.6 Mt) your row gives 205.1 / 215.9 Mt (−0.1% / −12%), not 133.5 / 88.2. Your file's baseline was 185.9 / 213.1, so it had been modified. MethReduc and NoGrowth irrigation both raise emissions.",
                 "Re-download the workbook, rerun from Current Trends, and swap MethReduc for HighGrowth."),
    "NDC_RMI": ("Excellent diagnosis that levers compete for the same land margin. Reproduces (204.7 / 246.5 Mt).",
                "MethReduc kept in the final row adds about 37 Mt of livestock CH₄, so the pathway ends above Current Trends in 2050 (+0.8%). Diet, trade and density not stated (filled with CT).",
                "Useful as the diagnostic run that shows the MethReduc bug. What changes with HighGrowth instead?"),
    "NDC_CLASS": ("Modal choice per lever across posted rows. Identical results to NDC_ZS/AIWR (food waste has no GHG effect).",
                  "The class's typical choice keeps livestock at BAUGrowth and falls short of the unconditional share (−10.4% in 2030, −14.7% in 2035).",
                  "What single change to the class consensus closes the gap to 15–17%? (Answer from the model: livestock HighGrowth.)"),
}

NOTES = [
    "Baseline: Current Trends in FABLEPAKUP51 = 205.31 Mt CO₂e (2030), 244.63 Mt (2050), AR6 GWP. All Δ are vs this baseline.",
    "NDC benchmarks applied to AFOLU (as in class): 2021 updated NDC, −50% vs BAU by 2030, 15% unconditional; NDC 3.0, −50% by 2035, 17% unconditional.",
    "'not stated' settings were filled with the Current Trends value (highlighted yellow in the xlsx). AWD 'MedGrowth' is a valid option and was run as posted.",
    "MethReduc (S7) is broken in this workbook: the livestock productivity table has no MethReduc rows, so productivity falls toward zero by 2050, herds grow and livestock CH₄ rises (≈170 Mt vs 133 Mt CT). No GHG formula applies a methane-reduction factor. Use HighGrowth to represent improved livestock.",
    "Food waste (S4) changes demand but not AFOLU emissions here; that is why NDC_ZS and NDC_AIWR match.",
    "Food security barely moves across pathways (≈2,210 kcal/cap/day, ≈38% undernourished in 2050). The AFOLU NDC levers do not by themselves fix food access.",
    "Explore every pathway: https://lums-wit.github.io/FABLE-explorer/ (Workbook tables → NDC → Assessment).",
]


def filled(p):
    m = MAP[MAP.pathway == p]
    return set(m.lever)


def pct(x):
    return f"{x:+.1%}".replace("-", "−")


rows = []
for p in ORDER:
    r = A.loc[p]
    rows.append({
        "Pathway": p, "GitHub": GH.get(p) or "—",
        "AFOLU 2030 (Mt)": round(r.AFOLU_2030, 1), "AFOLU 2050 (Mt)": round(r.AFOLU_2050, 1),
        "Δ2030 vs CT": r.dAFOLU_2030_vsCT, "Δ2035 vs CT": r.dAFOLU_2035_vsCT, "Δ2050 vs CT": r.dAFOLU_2050_vsCT,
        "NDC check 2030": r.NDC_band_2030, "NDC check 2035": r.NDC_band_2035,
        "Reported 2030": r.Reported2030, "Reported 2050": r.Reported2050,
        "Livestock CH4 2050": round(r.LiveCH4_2050, 1), "Rice CH4 2050": round(r.CropCH4_2050, 1),
        "Irrigation water vs CT": r.dIrrWater_vsCT, "Cropland vs CT": r.dCropland_vsCT,
        "Undernourishment 2050 (%)": round(r.PoU_2050, 1), "kcal/cap/day 2050": round(r.kcal_2050),
        "NDC levers left at CT": r.NDC_levers_ignored,
        "What worked": C[p][0], "Ignored / revisit": C[p][1], "Question for class": C[p][2],
    })
ct = A.loc["Current Trends"]
res = pd.DataFrame(rows)

# ---------------- xlsx ----------------
out = HERE / "discussion_pack.xlsx"
wb = openpyxl.Workbook()
k = wb.active
k.title = "Key"
k["A1"] = "FABLE-Pakistan AFOLU NDC pathways — model results and feedback (Discussion #12)"
k["A1"].font = Font(bold=True, size=13)
r0 = 3
for i, n in enumerate(NOTES):
    k.cell(r0 + i, 1, f"• {n}").alignment = Alignment(wrap_text=True, vertical="top")
r0 += len(NOTES) + 1
k.cell(r0, 1, "Column key").font = Font(bold=True)
KEY = [("Δ20xx vs CT", "Change in total AFOLU emissions vs Current Trends in that year (negative = cut)."),
       ("NDC check", "Below NDC share (<15%), Unconditional 2021 (≥15%), Unconditional NDC 3.0 (≥17%), Conditional (≥50%)."),
       ("Reported", "What the group posted in the thread; blank = no combined result posted."),
       ("Livestock / Rice CH4", "Methane in 2050, Mt CO₂e. CT: livestock 133.2, rice 23.8."),
       ("Irrigation water / Cropland vs CT", "2050, relative to Current Trends (positive = trade-off)."),
       ("Undernourishment", "Prevalence of undernourishment in 2050, %. CT 38.1%."),
       ("NDC levers left at CT", "NDC-linked levers the pathway did not change."),
       ("Yellow cell (Pathway_Selection)", "Not stated in the post; Current Trends value used.")]
for i, (a, b) in enumerate(KEY, 1):
    k.cell(r0 + i, 1, a).font = Font(bold=True)
    k.cell(r0 + i, 2, b).alignment = Alignment(wrap_text=True)
k.column_dimensions["A"].width = 60
k.column_dimensions["B"].width = 90

sel = wb.create_sheet("Pathway_Selection")
hdr = ["Pathway", "GitHub"] + [lab for _, lab in LEVERS]
sel.append(hdr)
yellow = PatternFill("solid", fgColor="FFF2CC")
for p in ["Current Trends"] + ORDER:
    f = filled(p) if p != "Current Trends" else set()
    sel.append([p, GH.get(p) or "—"] + [str(LV.at[p, key]) for key, _ in LEVERS])
    rr = sel.max_row
    for j, (key, _) in enumerate(LEVERS):
        if key in f:
            c = sel.cell(rr, 3 + j)
            c.fill = yellow
            c.comment = Comment("Not stated in the post; Current Trends value used.", "FABLE run")
        if p != "Current Trends" and str(LV.at[p, key]) != str(LV.at["Current Trends", key]):
            sel.cell(rr, 3 + j).font = Font(bold=True)
sel.cell(sel.max_row + 2, 1, "Bold = changed from Current Trends. Yellow = not stated, CT value used.")

rs = sel_res = wb.create_sheet("Results_and_Comments")
rs.append(list(res.columns))
for rec in res.itertuples(index=False):
    rs.append(list(rec))
pct_cols = {"Δ2030 vs CT", "Δ2035 vs CT", "Δ2050 vs CT", "Irrigation water vs CT", "Cropland vs CT"}
for j, col in enumerate(res.columns, 1):
    L = get_column_letter(j)
    rs.column_dimensions[L].width = 48 if col in ("What worked", "Ignored / revisit", "Question for class", "NDC levers left at CT") else 15
    for i in range(2, rs.max_row + 1):
        c = rs.cell(i, j)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if col in pct_cols:
            c.number_format = "+0.0%;-0.0%;0.0%"
for s in (sel, rs):
    for c in s[1]:
        c.font = Font(bold=True)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    s.freeze_panes = "C2"
for j in range(1, len(hdr) + 1):
    sel.column_dimensions[get_column_letter(j)].width = 16
wb.save(out)

# ---------------- markdown ----------------
md = ["# NDC pathways: model results and feedback", "",
      "All 15 rows from this thread were rerun on the same clean **Current Trends** baseline "
      "(FABLEPAKUP51: 205.31 Mt CO₂e in 2030, 244.63 Mt in 2050). Explore every pathway at "
      "https://lums-wit.github.io/FABLE-explorer/ (Workbook tables → NDC → Assessment). "
      "The attached `discussion_pack.xlsx` has the lever settings as run and all indicators.", "",
      "## Read this first", ""] + [f"- {n}" for n in NOTES[:-1]] + ["",
      "## Results", "",
      "| Pathway | GitHub | 2030 Mt | Δ2030 | Δ2035 | Δ2050 | NDC check (2030) | Trade-offs vs CT |",
      "|---|---|---|---|---|---|---|---|"]
for p in ORDER:
    r = A.loc[p]
    md.append(f"| {p} | `{GH.get(p) or '—'}` | {r.AFOLU_2030:.1f} | {pct(r.dAFOLU_2030_vsCT)} | "
              f"{pct(r.dAFOLU_2035_vsCT)} | {pct(r.dAFOLU_2050_vsCT)} | {r.NDC_band_2030} | {r.Tradeoffs} |")
md += ["", f"Current Trends: {ct.AFOLU_2030:.1f} Mt (2030), {ct.AFOLU_2050:.1f} Mt (2050).", "",
       "## Feedback by pathway", ""]
for p in ORDER:
    w, ig, q = C[p]
    md += [f"### {p} (`{GH.get(p) or 'class consensus'}`)", "",
           f"- **Worked:** {w}", f"- **Ignored / revisit:** {ig}", f"- **Question:** {q}", ""]
md += ["## For discussion", "",
       "1. Only three pathways clear the unconditional 2030 share, and all three use HighGrowth livestock. Is that a credible policy, or a model shortcut?",
       "2. No pathway reaches the 50% conditional cut by 2030. What would international finance have to pay for?",
       "3. Undernourishment stays near 38% in every pathway. Should the AFOLU NDC carry a food-security safeguard?",
       "4. The model has no direct methane-per-animal lever. What would you add to FABLE to represent Pakistan's livestock NDC measures?"]
(HERE / "discussion_pack.md").write_text("\n".join(md))
print("wrote", out, "and", HERE / "discussion_pack.md")
