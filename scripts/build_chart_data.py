#!/usr/bin/env python3
"""Write chart-data.json from the files in data/.

chart-data.json gives the "See the data" and "Download the data" buttons under these
charts on vitalcitynyc.org (vc-chart-tools) the numbers behind each one. Each entry's
key is the page it belongs to (bargaining-heatmap.html, naep-spending-scatter.html, state-reading-scores.html).
Rerun after any change to data/.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
B = json.loads((ROOT / "data" / "bargaining.json").read_text())
N = json.loads((ROOT / "data" / "naep-spending.json").read_text())
S = json.loads((ROOT / "data" / "state-reading-scores.json").read_text())
assert len(N["rows"]) == 51, len(N["rows"])   # 50 states + D.C.

out = {"charts": [
    {"key": "bargaining-heatmap",
     "title": "Teacher collective bargaining went from rare to nearly universal in 17 years — once states passed the law",
     "subtitle": "Percent of public-school teachers covered by collective bargaining agreements, by state",
     "tables": [{"name": "Percent of teachers covered",
                 "rows": [["State", "Bargaining law enacted"] + [str(y) for y in B["years"]]]
                         + [[s["name"], s["law_year"]] + s["values"] for s in B["states"]]}],
     "sources": [{"name": "Gregory M. Saltzman, The Growth of Teacher Bargaining and the Enactment of "
                          "Teacher Bargaining Laws (PhD dissertation, University of Wisconsin–Madison, 1981), "
                          "Table 2-1, transcribed from the published reproduction",
                  "url": ""}]},
    {"key": "naep-spending-scatter",
     "title": "More money, similar reading scores: state per-pupil spending barely predicts NAEP grade-4 reading",
     "subtitle": f"The 50 states and the District of Columbia (correlation r = {N['pearson_r']:.2f})",
     "tables": [{"name": "By state",
                 "rows": [["State", "NAEP grade-4 reading, 2024 (average scale score)",
                           "Per-pupil current spending, FY2023 ($)"]]
                         + [[r["state"], r["naep_g4_reading_2024"], r["ppspending_fy23"]] for r in N["rows"]]}],
     "sources": [{"name": "National Assessment of Educational Progress, 2024 Reading Assessment, grade 4, "
                          "public schools (NCES, The Nation’s Report Card)",
                  "url": "https://www.nationsreportcard.gov/"},
                 {"name": "U.S. Census Bureau, Annual Survey of School System Finances, FY2023, Table 8",
                  "url": "https://www2.census.gov/programs-surveys/school-finances/tables/2023/secondary-education-finance/"}]},
    {"key": "state-reading-scores",
     "title": S["title"],
     "subtitle": S["subtitle"],
     "decimals": 1,
     "tables": [{"name": "Percent proficient",
                 "rows": [["Grade"] + [str(y) for y in S["years"]]]
                         + [[r["grade"]] + r["values"] for r in S["rows"]]}],
     "sources": [{"name": S["source"], "url": ""}]},
]}
(ROOT / "chart-data.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print("wrote chart-data.json")
