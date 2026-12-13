import json,csv

def save_json(data,path):
    with open(path,"w",encoding="utf-8") as f: json.dump(data,f)
def load_json(path):
    with open(path,"r",encoding="utf-8") as f: return json.load(f)
def write_csv(rows,path):
    if not rows: return
    with open(path,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def read_csv(path):
    with open(path,"r",newline="",encoding="utf-8") as f: return list(csv.DictReader(f))
