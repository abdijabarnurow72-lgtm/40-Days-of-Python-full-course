def analyze_records(records):
    if not records: raise ValueError("Records cannot be empty")
    marks=[r["mark"] for r in records]
    if any(not isinstance(x,(int,float)) or not 0<=x<=100 for x in marks): raise ValueError("Marks must be between 0 and 100")
    return {"count":len(marks),"average":sum(marks)/len(marks),"highest":max(marks),"lowest":min(marks),"passing_count":sum(x>=50 for x in marks)}
def save_report(records,path):
    s=analyze_records(records)
    with open(path,"w",encoding="utf-8") as f:
        f.write("STUDENT PERFORMANCE REPORT\n")
        for key,value in s.items(): f.write(f"{key}: {value}\n")
