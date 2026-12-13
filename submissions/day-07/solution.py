def collect_student(name,mark1,mark2,mark3):
    total=mark1+mark2+mark3
    average=total/3
    return {"name":name.strip(),"total":total,"average":round(average,2),"average_text":f"{average:.2f}"}
