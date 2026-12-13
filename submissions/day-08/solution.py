def grade_mark(mark):
    if not 0 <= mark <= 100: raise ValueError("Mark must be 0-100")
    if mark >= 80: return "A"
    if mark >= 70: return "B"
    if mark >= 60: return "C"
    if mark >= 50: return "D"
    return "F"
