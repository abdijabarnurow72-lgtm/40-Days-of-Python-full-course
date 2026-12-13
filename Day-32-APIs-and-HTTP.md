# Day 32 — APIs, HTTP Requests and JSON Responses

**Level:** Advanced applications  
**Learning goal:** Request public API data and inspect HTTP responses safely.

## 1. What is an API?
An Application Programming Interface (API) lets software systems exchange information through an agreed interface. A web API commonly receives HTTP requests and returns a response, often in JSON format.

## 2. Key HTTP concepts
- `GET`: request data.
- `POST`: submit data to create/process something.
- Status `200`: request succeeded.
- Status `404`: resource not found.
- Status `500`: server-side error.

A status code is only one part of a response; inspect the response body and API documentation too.

## 3. Install requests
Activate your virtual environment and run:
```bash
python -m pip install requests
```

## 4. Make a GET request
Use the public JSONPlaceholder demo API for a simple learning example.

```python
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)
response.raise_for_status()
post = response.json()

print("Title:", post["title"])
print("Body:", post["body"])
```
The API is a demo service; do not assume its sample records represent live or real user data.

## 5. Handle request errors
```python
import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10
    )
    response.raise_for_status()
    data = response.json()
    print(data["title"])
except requests.exceptions.Timeout:
    print("The request timed out.")
except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)
except requests.exceptions.RequestException as error:
    print("Network/request error:", error)
```

## 6. Important API practices
- Read the API documentation and terms.
- Use timeouts.
- Handle failures and unexpected response data.
- Respect rate limits.
- Keep API keys out of source code and GitHub. Use environment variables or a secret manager for private keys.
- Send only data you are authorized to share.

## Practice
1. Request post 2 from JSONPlaceholder.
2. Display its user ID and title.
3. Request a URL that does not exist and inspect the status code.
4. Add timeout and exception handling.

## Daily challenge
Retrieve a list of posts from JSONPlaceholder, display the first five titles, and save the returned data to a JSON file.

---

**Previous:** [Day 31](Day-31-JSON-and-CSV.md)  
**Next:** [Day 33](Day-33-SQLite-Database.md)
