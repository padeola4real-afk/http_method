import requests

url =  "https://httpbin.org/delay/3"

try:
    response = requests.get(url, timeout=1)
    print(f"Status Code: {response.status_code}")

except requests.exceptions.Timeout as error:
    print(f"Request Timed Out: {error}")

print("program continue")