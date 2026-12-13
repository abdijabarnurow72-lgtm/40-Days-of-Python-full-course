def book_catalog(): return {"Python Basics":"Amina Yusuf","Data Science":"Ali Noor","SQL Essentials":"Hassan Omar"}
def format_catalog(catalog): return [f"{title} by {catalog[title]}" for title in sorted(catalog)]
