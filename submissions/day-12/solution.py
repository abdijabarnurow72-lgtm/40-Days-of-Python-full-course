def compare_sets(first,second):
    return {"union":first|second,"intersection":first&second,"first_only":first-second,"symmetric_difference":first^second}
def unpack_student(record): return tuple(record)
