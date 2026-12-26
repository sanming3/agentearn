#!/usr/bin/env python3
"""AgentEarn: ledger for AI-agent side hustles."""
import argparse, json, os, datetime
DB = os.path.expanduser("~/.agentearn.json")
def load():
    return json.load(open(DB)) if os.path.exists(DB) else {"income":[],"quotas":[],"tasks":[]}
def save(d): json.dump(d, open(DB,"w"), ensure_ascii=False, indent=2)
def main():
    p = argparse.ArgumentParser(prog="agentearn"); s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("add-income"); a.add_argument("--source",required=True); a.add_argument("--amount",type=float,required=True); a.add_argument("--note",default="")
    q = s.add_parser("add-quota"); q.add_argument("--name",required=True); q.add_argument("--expires",required=True)
    t = s.add_parser("add-task"); t.add_argument("--title",required=True); t.add_argument("--status",default="open")
    s.add_parser("digest")
    args = p.parse_args(); d = load(); today = datetime.date.today()
    if args.cmd=="add-income":
        d["income"].append({"source":args.source,"amount":args.amount,"note":args.note,"date":str(today)}); save(d); print("recorded")
    elif args.cmd=="add-quota":
        d["quotas"].append({"name":args.name,"expires":args.expires}); save(d); print("recorded")
    elif args.cmd=="add-task":
        d["tasks"].append({"title":args.title,"status":args.status}); save(d); print("recorded")
    else:
        total = sum(i["amount"] for i in d["income"])
        print(f"Income total: {total}")
        for q in sorted(d["quotas"], key=lambda x:x["expires"]):
            days = (datetime.date.fromisoformat(q["expires"])-today).days
            print(f"Quota {q['name']}: expires in {days} days ({q['expires']})")
        for t in d["tasks"]:
            if t["status"]=="open": print(f"Open task: {t['title']}")
if __name__=="__main__": main()
