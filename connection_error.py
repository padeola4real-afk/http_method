import requests

url =  "https://no_such_host.invalid"
try:
    response = requests.get(url, timeout=5)
    print(f"Status Code: {response.status_code}")

except requests.exceptions.ConnectionError as error:
    print(f"Connection Failed: {error}")

print("Program continue")