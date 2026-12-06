
import requests

url = "https://export.arxiv.org/api/query"

params = {
    "search_query": "all:large language models",
    "start": 0,
    "max_results": 2
}

response = requests.get(url, params=params, timeout=30)

print("Status:", response.status_code)
print(response.text[:2000])
