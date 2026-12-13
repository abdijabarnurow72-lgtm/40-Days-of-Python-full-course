def average_marks(marks):
    if not marks or any(mark<0 or mark>100 for mark in marks): raise ValueError("Marks must be between 0 and 100")
    return sum(marks)/len(marks)
