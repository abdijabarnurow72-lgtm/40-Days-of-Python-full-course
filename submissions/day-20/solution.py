def get_grade(mark):
    if not 0<=mark<=100: raise ValueError("Invalid mark")
    if mark>=80:return "A"
    if mark>=70:return "B"
    if mark>=60:return "C"
    if mark>=50:return "D"
    return "F"
def class_summary(records):
    if not records: raise ValueError("No records")
    grades={name:get_grade(mark) for name,mark in records.items()}
    return {"average":sum(records.values())/len(records),"grades":grades,"count":len(records)}
