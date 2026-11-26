import requests

url = url = "https://httpbin.org/status/404"

response = requests.get(url, timeout=10)
print(response.status_code)

try:
    response.raise_for_status()  
    print("Requests successful")
except requests.exceptions.HTTPError as error: # raise for 4xx and 5xx error
    print(f"HTTP Error: {error}")
print("Program continue")
