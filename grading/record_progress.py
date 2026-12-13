import json, os, sys
from datetime import datetime, timezone
from pathlib import Path
def read(p,default):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else default
def main():
    data=read(sys.argv[1],{})
    if data.get("schema_version")!=1: raise SystemExit("Invalid grading artifact.")
    login=os.environ["PR_AUTHOR"].strip()
    if not login: raise SystemExit("Missing GitHub identity.")
    book=read("docs/data/students.json",{"schema_version":1,"students":{}})
    s=book.setdefault("students",{}).setdefault(login,{"username":login,"display_name":login,"joined_at":datetime.now(timezone.utc).isoformat(),"total_points":0,"days_completed":0,"days":{},"activity":[]})
    run=str(os.environ["GRADING_RUN_ID"])
    if any(str(a.get("run_id"))==run for a in s["activity"]): print("Already recorded."); return
    now=datetime.now(timezone.utc).isoformat()
    for day,score in data.get("days",{}).items():
        old=s["days"].get(day,{"best_points":0,"attempts":0})
        old["attempts"]+=1; old["last_points"]=int(score["earned"])
        old["best_points"]=max(int(old["best_points"]),int(score["earned"]))
        old["last_attempt_at"]=now; old["checks"]=score.get("checks",[])
        s["days"][day]=old
    s["total_points"]=sum(int(x["best_points"]) for x in s["days"].values())
    s["days_completed"]=sum(1 for x in s["days"].values() if int(x["best_points"])>=25)
    s["last_active_at"]=now
    s["activity"].append({"run_id":run,"pull_request":int(os.environ["PR_NUMBER"]),"pull_request_url":os.environ["PR_URL"],"commit":os.environ["HEAD_SHA"],"recorded_at":now,"earned":int(data.get("earned",0)),"available":int(data.get("available",0)),"days_attempted":sorted(data.get("days",{}),key=int)})
    s["activity"]=s["activity"][-100:]; book["updated_at"]=now
    Path("docs/data/students.json").write_text(json.dumps(book,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(f"Recorded {login}: {s['total_points']}/1000 points.")
if __name__=="__main__": main()
