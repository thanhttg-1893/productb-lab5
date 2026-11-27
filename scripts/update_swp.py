#!/usr/bin/env python3
"""Write reviewed SWP values into the Project field "SWP" (the step an AI Agent runs after the PL review).

Input CSV: key,swp   (key = backlog key, e.g. F-SCH-03.1)
Rules: only the SWP field is written; issues that are CLOSED and already have SWP are skipped (no re-scoring).
Usage: python3 scripts/update_swp.py --csv swp.csv [--dry-run]
"""
import argparse, csv, json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def gql(q, **v):
    r = subprocess.run(["gh", "api", "graphql", "--input", "-"], input=json.dumps({"query": q, "variables": v}), capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr)
    return json.loads(r.stdout)["data"]
ap = argparse.ArgumentParser(); ap.add_argument("--csv", required=True); ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()
s = json.load(open(os.path.join(ROOT, "scripts", "state.json"))); pid = s["project"]["id"]; fid = s["fields"]["SWP"]
for row in csv.DictReader(open(a.csv)):
    st = s["issues"].get(row["key"])
    if not st: print("NOT FOUND", row["key"]); continue
    cur = gql("""query($i:ID!){node(id:$i){... on ProjectV2Item{content{... on Issue{state}} fieldValueByName(name:"SWP"){... on ProjectV2ItemFieldNumberValue{number}}}}}""", i=st["item"])["node"]
    if cur["content"]["state"] == "CLOSED" and cur["fieldValueByName"]:
        print("SKIP closed, already scored:", row["key"]); continue
    print(("DRY " if a.dry_run else "SET ") + f"{row['key']} (#{st['number']}) SWP={row['swp']}")
    if not a.dry_run:
        gql("mutation($p:ID!,$i:ID!,$f:ID!,$v:ProjectV2FieldValue!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:$v}){projectV2Item{id}}}",
            p=pid, i=st["item"], f=fid, v={"number": float(row["swp"])})
