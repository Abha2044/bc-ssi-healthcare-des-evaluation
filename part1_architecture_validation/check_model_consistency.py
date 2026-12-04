"""Fail if the model and the criterion derivation disagree.

Run after any change to models/r7_reference_assessment.json.
Checks that every check has a derivation row, that scope labels match, and
that no row describes a check the model no longer has.
"""
import csv, json, sys
from pathlib import Path

m = json.loads(Path("models/r7_reference_assessment.json").read_text(encoding="utf-8-sig"))
checks = {c["id"] for c in m["checks"]}
req = set()
for cap in m["capabilities"]: req |= set(cap["mandatory_checks"])
supp = set(m.get("supplementary_flow_checks", []))
scope = {c: ("Direct" if c in req else "Supplementary" if c in supp else "Diagnostic") for c in checks}

with Path("evidence/r7_criterion_derivation.csv").open(newline="", encoding="utf-8-sig") as fh:
    rows = list(csv.DictReader(fh))
have = {r["check_id"] for r in rows}

problems = []
if checks - have:
    problems.append(f"checks with no derivation row: {sorted(checks - have)}")
if have - checks:
    problems.append(f"derivation rows for checks not in the model: {sorted(have - checks)}")
for r in rows:
    if r["check_id"] in scope and r.get("assessment_scope") != scope[r["check_id"]]:
        problems.append(f"{r['check_id']}: scope is '{r.get('assessment_scope')}', model says '{scope[r['check_id']]}'")
    if "assessment_table_check" in r and not r.get("assessment_table_check"):
        problems.append(f"{r['check_id']}: no assessment_table_check mapping")

for p in problems: print("  " + p, file=sys.stderr)
print(f"{len(checks)} checks, {len(rows)} derivation rows — " +
      ("consistent" if not problems else f"{len(problems)} problem(s)"))
sys.exit(1 if problems else 0)
