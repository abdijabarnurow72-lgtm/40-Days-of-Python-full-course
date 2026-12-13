import json, os, re, sys, unittest
from pathlib import Path

def points(value):
    if not isinstance(value,int) or value<0: raise ValueError("Points must be a non-negative integer.")
    def decorate(fn): fn.points=value; return fn
    return decorate

class Result(unittest.TextTestResult):
    def __init__(self,*a,**k): super().__init__(*a,**k); self.earned=0; self.available=0; self.rows=[]
    @staticmethod
    def weight(t): return int(getattr(getattr(t,getattr(t,"_testMethodName",""),None),"points",0))
    def addSuccess(self,t):
        super().addSuccess(t); v=self.weight(t); self.earned+=v; self.available+=v; self.rows.append({"test":t.id(),"status":"PASS","earned":v,"available":v})
    def addFailure(self,t,e):
        super().addFailure(t,e); v=self.weight(t); self.available+=v; self.rows.append({"test":t.id(),"status":"FAIL","earned":0,"available":v})
    def addError(self,t,e):
        super().addError(t,e); v=self.weight(t); self.available+=v; self.rows.append({"test":t.id(),"status":"ERROR","earned":0,"available":v})
    def addSkip(self,t,r):
        super().addSkip(t,r); self.rows.append({"test":t.id(),"status":"SKIP","earned":0,"available":0})
class Runner(unittest.TextTestRunner): resultclass=Result
def flatten(s):
    for x in s:
        if isinstance(x,unittest.TestSuite): yield from flatten(x)
        else: yield x
def day_of(name):
    m=re.search(r"test_day(\d+)",name); return int(m.group(1)) if m else None
def main():
    root=Path(__file__).resolve().parents[1]; os.chdir(root)
    tests=list(flatten(unittest.TestLoader().discover(str(root/"tests"),pattern="test_*.py",top_level_dir=str(root))))
    selected=os.environ.get("TEST_DAYS","").strip()
    if selected:
        wanted={int(x) for x in selected.split(",") if x.strip().isdigit()}
        tests=[t for t in tests if day_of(t.id()) in wanted]
    if not tests: print("No tests found for the changed submission days"); return 2
    r=Runner(verbosity=2).run(unittest.TestSuite(tests)); days={}
    for row in r.rows:
        d=day_of(row["test"])
        if d is None: continue
        x=days.setdefault(str(d),{"earned":0,"available":0,"passed":0,"failed":0,"errors":0,"skipped":0,"checks":[]})
        x["earned"]+=row["earned"]; x["available"]+=row["available"]; x["checks"].append(row)
        key={"PASS":"passed","FAIL":"failed","ERROR":"errors","SKIP":"skipped"}[row["status"]]; x[key]+=1
    payload={"schema_version":1,"earned":r.earned,"available":r.available,"tests_run":r.testsRun,
      "passed":sum(1 for row in r.rows if row['status']=='PASS'),"failed":len(r.failures),"errors":len(r.errors),"skipped":len(r.skipped),"days":days}
    Path("grade-result.json").write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    lines=["## Python Challenge — Automatic grading","",f"**Points earned: {r.earned}/{r.available}**",
      f"**Progress against full course: {r.earned}/1000 ({r.earned/10:.1f}%)**","","| Day | Earned | Available | Passed | Failed | Errors |","|---:|---:|---:|---:|---:|---:|"]
    for d,x in sorted(days.items(),key=lambda z:int(z[0])): lines.append(f"| {d} | {x['earned']} | {x['available']} | {x['passed']} | {x['failed']} | {x['errors']} |")
    lines += ["",f"- Passed: {sum(1 for row in r.rows if row['status']=='PASS')}",f"- Failed: {len(r.failures)}",f"- Errors: {len(r.errors)}",f"- Skipped: {len(r.skipped)}",
      "","> This is a submission snapshot. Permanent points are recorded only after the pull request is merged."]
    out="\n".join(lines)+"\n"; summary=os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a",encoding="utf-8") as f: f.write(out)
    else: print(out)
    if r.testsRun==len(r.skipped): return 1
    return 1 if r.failures or r.errors else 0
if __name__=="__main__": sys.exit(main())
