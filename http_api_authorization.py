import requests

header = {"Accept" :"application/json"}

try:
    response = requests.get("http://127.0.0.1:8000/items/15?include_review=true", headers=header)
    data = response.json()
    print(data)
except requests.exceptions.RequestException as error:
    print(error)

print(response.status_code)







# print(data)
# print(response.status_code)
# print(response.headers)
# print(response.text)





































# import os
# from request_exercise import fetch_url


# url = "https://httpbin.org/headers"

# token = os.environ.get("API_TOKEN")
# auth = {"authorization" : f"Bearer {token}"}

# try:
#     if token:
#         response = fetch_url(url, headers=auth)
#     else:
#         raise ValueError("Token not Supplied")
#     print(response.request.headers)
# except requests.exceptions.HTTPError as error:
#     print(error)