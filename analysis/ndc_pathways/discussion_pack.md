# NDC pathways: model results and feedback

All 15 rows from this thread were rerun on the same clean **Current Trends** baseline (FABLEPAKUP51: 205.31 Mt CO₂e in 2030, 244.63 Mt in 2050). Explore every pathway at https://lums-wit.github.io/FABLE-explorer/ (Workbook tables → NDC → Assessment). The attached `discussion_pack.xlsx` has the lever settings as run and all indicators.

## Read this first

- Baseline: Current Trends in FABLEPAKUP51 = 205.31 Mt CO₂e (2030), 244.63 Mt (2050), AR6 GWP. All Δ are vs this baseline.
- NDC benchmarks applied to AFOLU (as in class): 2021 updated NDC, −50% vs BAU by 2030, 15% unconditional; NDC 3.0, −50% by 2035, 17% unconditional.
- 'not stated' settings were filled with the Current Trends value (highlighted yellow in the xlsx). AWD 'MedGrowth' is a valid option and was run as posted.
- MethReduc (S7) is broken in this workbook: the livestock productivity table has no MethReduc rows, so productivity falls toward zero by 2050, herds grow and livestock CH₄ rises (≈170 Mt vs 133 Mt CT). No GHG formula applies a methane-reduction factor. Use HighGrowth to represent improved livestock.
- Food waste (S4) changes demand but not AFOLU emissions here; that is why NDC_ZS and NDC_AIWR match.
- Food security barely moves across pathways (≈2,210 kcal/cap/day, ≈38% undernourished in 2050). The AFOLU NDC levers do not by themselves fix food access.

## Results

| Pathway | GitHub | 2030 Mt | Δ2030 | Δ2035 | Δ2050 | NDC check (2030) | Trade-offs vs CT |
|---|---|---|---|---|---|---|---|
| NDC_HEHM | `HafsahNasir` | 165.0 | −19.6% | −25.8% | −36.3% | Unconditional NDC 3.0 (≥17%) | none |
| NDC_KK | `khadijahahmedkhan` | 164.2 | −20.0% | −26.1% | −36.1% | Unconditional NDC 3.0 (≥17%) | water +10% |
| NDC_AU | `amarmoeen09-hub` | 160.3 | −21.9% | −29.0% | −53.4% | Unconditional NDC 3.0 (≥17%) | none |
| NDC_ZS | `zenab-s` | 184.0 | −10.4% | −14.7% | −32.9% | Below NDC share | none |
| NDC_AIWR | `amalimrann1` | 184.0 | −10.4% | −14.7% | −32.9% | Below NDC share | none |
| NDC_THH | `TalhaHassanUlHaq` | 185.1 | −9.9% | −14.0% | −31.5% | Below NDC share | none |
| NDC_AA | `alber-abbas` | 199.6 | −2.8% | −9.4% | −33.0% | Below NDC share | water +17%; cropland +9% |
| NDC_ZAM | `MustafaAli-11` | 200.6 | −2.3% | −8.4% | −31.6% | Below NDC share | water +17%; cropland +9% |
| NDC_MISI | `MIbrahim-17` | 201.1 | −2.0% | −7.5% | −28.8% | Below NDC share | water +17%; cropland +9% |
| NDC_AMHA | `Dreadlock375` | 187.8 | −8.5% | −15.2% | −29.6% | Below NDC share | undernourishment +2.9 pp |
| NDC_ARZ | `raheemzafar512` | 191.9 | −6.5% | −9.8% | −13.2% | Below NDC share | none |
| NDC_TSAM | `siddique461` | 196.0 | −4.5% | −6.5% | −3.0% | Below NDC share | none |
| NDC_HKYA | `hadiknaim` | 205.1 | −0.1% | −1.0% | −11.8% | Below NDC share | none |
| NDC_RMI | `Rameen21-ui` | 204.7 | −0.3% | −1.5% | +0.8% | Below NDC share | 2050 above BAU |
| NDC_CLASS | `—` | 184.0 | −10.4% | −14.7% | −32.9% | Below NDC share | none |

Current Trends: 205.3 Mt (2030), 244.6 Mt (2050).

## Feedback by pathway

### NDC_HEHM (`HafsahNasir`)

- **Worked:** Clears the unconditional 2030 share (−19.6%) on the common baseline. HighGrowth livestock cuts livestock CH₄ from 133 to 85 Mt, the biggest single lever. Irrigation water falls 10% vs CT.
- **Ignored / revisit:** AWD left at NoGrowth, so rice CH₄ stays at 23 Mt; HighGrowth AWD would add roughly −12 Mt by 2050. The 2050 cut (−36%) is shallower than 2030 suggests.
- **Question:** Is HighGrowth livestock productivity (fewer animals per litre of milk) realistic for Pakistan's smallholder herds, and what would it take?

### NDC_KK (`khadijahahmedkhan`)

- **Worked:** Model run reaches −20.0% in 2030, above the unconditional share, using HighGrowth livestock and no deforestation.
- **Ignored / revisit:** Exact settings were not posted; AWD, ruminant density, crop productivity and diet were filled with Current Trends values. Your reported 190 Mt differs from the model's 164 Mt, so the posted row and the run you did probably differ. HighGrowth irrigation raises blue water 10% above CT.
- **Question:** Which lever settings did you actually use? Post the PATHWAYS row so the run can be reproduced.

### NDC_AU (`amarmoeen09-hub`)

- **Worked:** No combined result was posted, but the model run of your row is the deepest cut in the class: −21.9% in 2030, −29% in 2035 and −53% in 2050, past the 50% conditional mark by 2050. It is the only row that combines HighGrowth livestock, HighGrowth crops and HighGrowth AWD.
- **Ignored / revisit:** Diet left unchanged. The combined result was never checked against your single-lever table.
- **Question:** Your single levers add to more than the combined cut. Which levers overlap, and why?

### NDC_ZS (`zenab-s`)

- **Worked:** Clean, complete row; reproduces exactly (184.0 / 164.2 Mt). HighGrowth crops and HighGrowth AWD both pull in the right direction.
- **Ignored / revisit:** Livestock left at BAUGrowth, so the largest source (livestock CH₄, 129 Mt in 2050) is untouched. That is why 2030 stays at −10.4%, below the 15–17% share.
- **Question:** Which target should we compare against: the 2021 NDC (2030) or NDC 3.0 (2035)? Against NDC 3.0 you reach −14.7% in 2035.

### NDC_AIWR (`amalimrann1`)

- **Worked:** Reproduces (184.0 / 164.2 Mt). The good question on why the combined cut is smaller than the sum of single levers.
- **Ignored / revisit:** Results identical to NDC_ZS: this is a model feature, not your error. The food-waste lever (S4) changes demand but not AFOLU emissions in this workbook. Livestock left at BAUGrowth.
- **Question:** If food-waste reduction does not lower emissions in FABLE, what does it buy for Pakistan (food security, land, water)?

### NDC_THH (`TalhaHassanUlHaq`)

- **Worked:** Complete row; reproduces (185.1 / 167.6 Mt). Clear breakdown of 2050 sources.
- **Ignored / revisit:** Livestock left at BAUGrowth, so 2030 is −9.9%. 10bn Tree Tsunami and NDC protected areas show little or no effect in this workbook; check the scenario definitions before reading that as a policy result.
- **Question:** How much forest area does the 10bn Tree Tsunami add by 2030 in the model, compared with the government's claimed area?

### NDC_AA (`alber-abbas`)

- **Worked:** Clean single-lever work; reproduces exactly (199.6 / 163.8 Mt). Correctly dropped MethReduc and flagged it as a possible bug (confirmed, see notes).
- **Ignored / revisit:** 2030 cut only −2.8%. MiddleGrowth crops leave cropland 9% and blue water 17% above CT; livestock at BAUGrowth.
- **Question:** Why does a pathway with a −33% cut in 2050 do so little by 2030? What is slow in the model?

### NDC_ZAM (`MustafaAli-11`)

- **Worked:** Best trade-off reporting: blue water +16.5%, cropland moving into natural land, undernourishment near 38%. Model confirms these.
- **Ignored / revisit:** 2030 cut −2.3%. Food waste, diet and ruminant density were not stated (filled with CT). Livestock at BAUGrowth.
- **Question:** Your per-animal methane question: the model has no per-animal CH₄ lever. What instrument would you add to the NDC?

### NDC_MISI (`MIbrahim-17`)

- **Worked:** Reported the irrigation water trade-off (+16.5%, confirmed). Raised the livestock methane target question.
- **Ignored / revisit:** AWD and trade settings were not stated (filled with CT); crop CH₄ is the highest in the class (31 Mt vs 23.8 CT) with AWD not set. 2030 cut −2.0%.
- **Question:** Should the next NDC carry a separate livestock methane target? What would it be in Mt?

### NDC_AMHA (`Dreadlock375`)

- **Worked:** Only group to test diet and trade, and rightly treated them as supplementary. This row cuts irrigation water 29% and cropland 15% vs CT, the largest land and water savings in the class.
- **Ignored / revisit:** Model run (no results were posted): −8.5% in 2030. The EAT-Lancet diet lowers supply to 2,159 kcal and raises undernourishment from 38% to 41%. Trade adjustment and urban expansion were changed from CT without a reason.
- **Question:** Can a diet shift be part of an AFOLU NDC when a third of Pakistanis are already undernourished?

### NDC_ARZ (`raheemzafar512`)

- **Worked:** Good source attribution (livestock CH₄ ≈ 64%, fertiliser N₂O ≈ 18%) and a well-posed enteric fermentation question.
- **Ignored / revisit:** Only three levers set; the rest run at CT, so the model gives −6.5% in 2030 and −13% in 2050.
- **Question:** Given your own attribution, which lever addresses the 64%?

### NDC_TSAM (`siddique461`)

- **Worked:** Asked the right question about cutting methane without hurting milk output.
- **Ignored / revisit:** MethReduc is broken in this workbook (see notes) and NoGrowth irrigation raises emissions. The model run gives only −4.5% in 2030 and −3% in 2050. With HighGrowth livestock instead, this row would be much deeper.
- **Question:** Rerun with HighGrowth livestock and LowGrowth irrigation. How far does it move?

### NDC_HKYA (`hadiknaim`)

- **Worked:** Ambitious framing and a good smallholder finance question.
- **Ignored / revisit:** On the common Current Trends baseline (205.3 / 244.6 Mt) your row gives 205.1 / 215.9 Mt (−0.1% / −12%), not 133.5 / 88.2. Your file's baseline was 185.9 / 213.1, so it had been modified. MethReduc and NoGrowth irrigation both raise emissions.
- **Question:** Re-download the workbook, rerun from Current Trends, and swap MethReduc for HighGrowth.

### NDC_RMI (`Rameen21-ui`)

- **Worked:** Excellent diagnosis that levers compete for the same land margin. Reproduces (204.7 / 246.5 Mt).
- **Ignored / revisit:** MethReduc kept in the final row adds about 37 Mt of livestock CH₄, so the pathway ends above Current Trends in 2050 (+0.8%). Diet, trade and density not stated (filled with CT).
- **Question:** Useful as the diagnostic run that shows the MethReduc bug. What changes with HighGrowth instead?

### NDC_CLASS (`—`)

- **Worked:** Modal choice per lever across posted rows. Identical results to NDC_ZS/AIWR (food waste has no GHG effect).
- **Ignored / revisit:** The class's typical choice keeps livestock at BAUGrowth and falls short of the unconditional share (−10.4% in 2030, −14.7% in 2035).
- **Question:** What single change to the class consensus closes the gap to 15–17%? (Answer from the model: livestock HighGrowth.)

## For discussion

1. Only three pathways clear the unconditional 2030 share, and all three use HighGrowth livestock. Is that a credible policy, or a model shortcut?
2. No pathway reaches the 50% conditional cut by 2030. What would international finance have to pay for?
3. Undernourishment stays near 38% in every pathway. Should the AFOLU NDC carry a food-security safeguard?
4. The model has no direct methane-per-animal lever. What would you add to FABLE to represent Pakistan's livestock NDC measures?