import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url, timeout=10)
data = response.json()

print(type(data))
print(data["title"])
print(response.headers["content-type"])
print(response.headers.get("cache-control"))
print(response.headers.get("content-encoding"))
