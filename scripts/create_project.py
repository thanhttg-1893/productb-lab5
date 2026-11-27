#!/usr/bin/env python3
"""Create labels, issues (epic -> issue -> sub-issue), a public GitHub Project (v2) with fields
SWP / Giờ ước lượng / Người phụ trách (giả định) / Iteration, and fill Status + Iteration for Sprint 1.

Requires: GitHub CLI `gh` logged in with scopes repo + project:
    gh auth login            (once)
    gh auth refresh -s project
Usage:
    python3 scripts/create_project.py --repo <owner>/<repo> --dry-run   # print plan only
    python3 scripts/create_project.py --repo <owner>/<repo>             # create everything
Safe to re-run: progress is kept in scripts/state.json and finished steps are skipped.
"""
import argparse, json, os, subprocess, sys, time, csv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "scripts", "state.json")
OWNERS = ["PL", "BA", "BE1", "BE2", "FE1", "QA1"]
LABELS = {"epic": "5319E7", "sub-task": "BFD4F2", "clarify": "FBCA04", "nfr": "0E8A16", "driver-hours-2024": "B60205", "blocked": "000000"}
SPRINTS = [("Sprint 1", "2026-11-30", 14), ("Sprint 2", "2026-12-14", 14)]
BLOCKED = {"F-SCH-08.3", "Q-02", "F-OUT-03.3"}

def gh(args, input_json=None):
    r = subprocess.run(["gh"] + args, capture_output=True, text=True, input=json.dumps(input_json) if input_json else None)
    if r.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:3])}… failed: {r.stderr.strip()}")
    return json.loads(r.stdout) if r.stdout.strip() else {}

def gql(query, **vars):
    return gh(["api", "graphql", "--input", "-"], {"query": query, "variables": vars})["data"]

def load():
    return json.load(open(STATE)) if os.path.exists(STATE) else {"issues": {}, "project": {}, "fields": {}}

def save(s): json.dump(s, open(STATE, "w"), indent=1)

def body(it, by):
    lines = [f"**Loại:** {it['type']} · **Epic:** {it['epic']} · **Người phụ trách (giả định):** {it['owner']}",
             f"**Giờ ước lượng:** {it['hours']}" + (f" ({it.get('rule')})" if it.get("rule") else ""),
             f"**Spec / yêu cầu:** {it.get('spec') or '—'}"]
    if it["type"] == "epic":
        lines.append("Epic gom các issue của một nhóm chức năng. Xem `task-breakdown.md`.")
    lines.append("**Định nghĩa xong:** xem `task-breakdown.md` §1.")
    return "\n\n".join(lines)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--repo", required=True); ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--title", default="Product B — Backlog (LAB-5)"); a = ap.parse_args()
    owner, repo = a.repo.split("/")
    items = json.load(open(os.path.join(ROOT, "backlog", "backlog.json")))
    sprint = {r["key"]: r for r in csv.DictReader(open(os.path.join(ROOT, "backlog", "backlog.csv"))) if r["iteration"]}
    order = [i for i in items if i["type"] == "epic"] + [i for i in items if i["type"] == "issue"] + [i for i in items if i["type"] == "sub"]
    if a.dry_run:
        print(f"Would create {len(LABELS)} labels, {len(order)} issues, 1 project, 3 fields + iteration ({len(SPRINTS)} sprints), {len(sprint)} items in Sprint 1")
        for i in order[:5]: print("  e.g.", i["title"], "→ parent", i["parent"])
        return
    s = load(); by = {i["key"]: i for i in items}
    # 1. labels
    for n, c in LABELS.items():
        try: gh(["api", f"repos/{owner}/{repo}/labels", "-f", f"name={n}", "-f", f"color={c}"])
        except RuntimeError as e:
            if "already_exists" not in str(e): print("label", n, e)
    # 2. issues
    for it in order:
        if it["key"] in s["issues"]: continue
        args = ["api", f"repos/{owner}/{repo}/issues", "-f", f"title={it['title']}", "-f", f"body={body(it, by)}"]
        for l in it["labels"] + (["blocked"] if it["key"] in BLOCKED else []): args += ["-f", f"labels[]={l}"]
        r = gh(args); s["issues"][it["key"]] = {"number": r["number"], "id": r["id"], "node_id": r["node_id"]}; save(s)
        print("issue", it["key"], "#", r["number"]); time.sleep(1.2)   # stay under content-creation rate limits
    # 3. sub-issue links (epic -> issue, issue -> sub-issue)
    for it in order:
        if not it["parent"] or s["issues"][it["key"]].get("linked"): continue
        p = s["issues"][it["parent"]]["number"]
        try: gh(["api", "-X", "POST", f"repos/{owner}/{repo}/issues/{p}/sub_issues", "-F", f"sub_issue_id={s['issues'][it['key']]['id']}"])
        except RuntimeError as e:
            if "already" not in str(e).lower(): raise
        s["issues"][it["key"]]["linked"] = True; save(s)
    # 4. project
    if not s["project"]:
        uid = gql("query{viewer{id}}")["viewer"]["id"]
        p = gql("mutation($o:ID!,$t:String!){createProjectV2(input:{ownerId:$o,title:$t}){projectV2{id number url}}}", o=uid, t=a.title)["createProjectV2"]["projectV2"]
        rid = gql("query($o:String!,$n:String!){repository(owner:$o,name:$n){id}}", o=owner, n=repo)["repository"]["id"]
        gql("mutation($p:ID!,$r:ID!){linkProjectV2ToRepository(input:{projectId:$p,repositoryId:$r}){repository{id}}}", p=p["id"], r=rid)
        gql("mutation($p:ID!){updateProjectV2(input:{projectId:$p,public:true}){projectV2{public}}}", p=p["id"])
        s["project"] = p; save(s); print("project", p["url"])
    pid = s["project"]["id"]
    # 5. fields
    def mk(name, dtype, extra=""):
        if name in s["fields"]: return
        q = f'mutation($p:ID!){{createProjectV2Field(input:{{projectId:$p,dataType:{dtype},name:"{name}"{extra}}}){{projectV2Field{{... on ProjectV2Field{{id}} ... on ProjectV2SingleSelectField{{id}} ... on ProjectV2IterationField{{id}}}}}}}}'
        try:
            s["fields"][name] = gql(q, p=pid)["createProjectV2Field"]["projectV2Field"]["id"]; save(s)
        except RuntimeError as e:
            print(f"!! Không tạo được field {name}: {e}\n   Tạo tay trên Project rồi chạy lại script."); sys.exit(1)
    mk("SWP", "NUMBER"); mk("Giờ ước lượng", "NUMBER")
    opts = ",".join(f'{{name:"{o}",color:GRAY,description:""}}' for o in OWNERS)
    mk("Người phụ trách (giả định)", "SINGLE_SELECT", f",singleSelectOptions:[{opts}]")
    its = ",".join(f'{{title:"{t}",startDate:"{d}",duration:{n}}}' for t, d, n in SPRINTS)
    mk("Iteration", "ITERATION", f',iterationConfiguration:{{startDate:"{SPRINTS[0][1]}",duration:14,iterations:[{its}]}}')
    meta = gql("""query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{
        ... on ProjectV2SingleSelectField{id name options{id name}}
        ... on ProjectV2IterationField{id name configuration{iterations{id title}}}}}}}}""", p=pid)["node"]["fields"]["nodes"]
    status = next(f for f in meta if f.get("name") == "Status"); sopt = {o["name"]: o["id"] for o in status["options"]}
    who = next(f for f in meta if f.get("name") == "Người phụ trách (giả định)"); wopt = {o["name"]: o["id"] for o in who["options"]}
    itf = next(f for f in meta if f.get("name") == "Iteration"); iopt = {i["title"]: i["id"] for i in itf["configuration"]["iterations"]}
    setv = "mutation($p:ID!,$i:ID!,$f:ID!,$v:ProjectV2FieldValue!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:$v}){projectV2Item{id}}}"
    # 6. items + values
    for it in order:
        st = s["issues"][it["key"]]
        if st.get("item_done"): continue
        if "item" not in st:
            st["item"] = gql("mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}", p=pid, c=st["node_id"])["addProjectV2ItemById"]["item"]["id"]
        if it["type"] != "epic":
            gql(setv, p=pid, i=st["item"], f=s["fields"]["Giờ ước lượng"], v={"number": float(it["hours"])})
        gql(setv, p=pid, i=st["item"], f=who["id"], v={"singleSelectOptionId": wopt[it["owner"]]})
        if it["key"] in sprint:
            gql(setv, p=pid, i=st["item"], f=itf["id"], v={"iterationId": iopt["Sprint 1"]})
            gql(setv, p=pid, i=st["item"], f=status["id"], v={"singleSelectOptionId": sopt[sprint[it["key"]]["status"]]})
        else:
            gql(setv, p=pid, i=st["item"], f=status["id"], v={"singleSelectOptionId": sopt["Todo"]})
        st["item_done"] = True; save(s)
    print("Done. Project:", s["project"]["url"], "\nNext: python3 scripts/fill_numbers.py")

if __name__ == "__main__":
    main()
