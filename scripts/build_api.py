#!/usr/bin/env python3
"""Build the static JSON API in docs/v1 from data/us-homeschool-rules.json."""
import json, shutil, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://year-bound.github.io/homeschool-laws/v1"
NAMES = dict(p.split(":") for p in """AL:Alabama,AK:Alaska,AZ:Arizona,AR:Arkansas,CA:California,CO:Colorado,CT:Connecticut,DE:Delaware,DC:District of Columbia,FL:Florida,GA:Georgia,HI:Hawaii,ID:Idaho,IL:Illinois,IN:Indiana,IA:Iowa,KS:Kansas,KY:Kentucky,LA:Louisiana,ME:Maine,MD:Maryland,MA:Massachusetts,MI:Michigan,MN:Minnesota,MS:Mississippi,MO:Missouri,MT:Montana,NE:Nebraska,NV:Nevada,NH:New Hampshire,NJ:New Jersey,NM:New Mexico,NY:New York,NC:North Carolina,ND:North Dakota,OH:Ohio,OK:Oklahoma,OR:Oregon,PA:Pennsylvania,RI:Rhode Island,SC:South Carolina,SD:South Dakota,TN:Tennessee,TX:Texas,UT:Utah,VT:Vermont,VA:Virginia,WA:Washington,WV:West Virginia,WI:Wisconsin,WY:Wyoming""".split(","))
TOPICS = ["notice", "teacher", "subjects", "days_hours", "assessment", "records"]
data = json.loads((ROOT / "data/us-homeschool-rules.json").read_text())
rows = next(v for v in data.values() if isinstance(v, list))
meta = {"license": "CC BY 4.0", "source": "Yearbound (https://yearbound.org/homeschool-laws-dataset)",
        "updated": data["updated"], "disclaimer": "Compiled from official sources. Not legal advice; check the linked source before you act."}
out = ROOT / "docs/v1"
shutil.rmtree(out, ignore_errors=True)
def write(path, body):
    p = out / path; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({**meta, **body}, ensure_ascii=False, indent=1) + "\n")
assert {r["state"] for r in rows} == set(NAMES) and {r["topic"] for r in rows} == set(TOPICS)
index = []
for code in sorted(NAMES):
    mine = [r for r in rows if r["state"] == code]
    options = {}
    for r in mine:
        o = options.setdefault(r["option_id"], {"id": r["option_id"], "name": r["option_name"], "legal_basis": r["legal_basis"], "rules": []})
        o["rules"].append({k: r[k] for k in ("topic", "rule", "value", "status", "source_title", "source_url", "quote", "read", "note")})
    write(f"states/{code}.json", {"state": code, "name": NAMES[code], "options": list(options.values())})
    index.append({"state": code, "name": NAMES[code], "options": len(options), "url": f"{BASE}/states/{code}.json"})
write("states.json", {"states": index})
for t in TOPICS:
    write(f"topics/{t}.json", {"topic": t, "rules": [{**r, "name": NAMES[r["state"]]} for r in rows if r["topic"] == t]})
write("all.json", {"rules": rows})
print(len(rows), "rows,", len(index), "states,", len(list(out.rglob("*.json"))), "files")
