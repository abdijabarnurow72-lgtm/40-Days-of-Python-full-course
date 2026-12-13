def summarize_marks(marks):
    if not marks: raise ValueError("Marks cannot be empty")
    return {"count":len(marks),"total":sum(marks),"average":sum(marks)/len(marks),"highest":max(marks),"lowest":min(marks),"sorted":sorted(marks)}
