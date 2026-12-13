def write_entry(path,text):
    with open(path,"w",encoding="utf-8") as f: f.write(text)
def append_entry(path,text):
    with open(path,"a",encoding="utf-8") as f: f.write(text)
def read_entries(path):
    with open(path,"r",encoding="utf-8") as f: return f.read()
