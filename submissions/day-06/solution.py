def clean_username(text): return text.strip().lower()
def string_report(text):
    text=text.strip()
    return {"upper":text.upper(),"lower":text.lower(),"title":text.title(),"first":text[0],"last":text[-1],"length":len(text)}
