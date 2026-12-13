def extract_titles(posts,limit=5): return [post["title"] for post in posts[:limit]]
def response_is_success(status_code): return 200<=status_code<300
