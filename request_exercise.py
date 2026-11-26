import requests

def fetch_url(url, params=None, headers=None):

    response = requests.get(url, params=params, headers=headers, timeout=5)
    response.raise_for_status()
    return response


# url =  "https://jsonplaceholder.typicode.com/posts"

# parameter = {    "userId" : 1}
# header = {"accept" : "application/json"}
# response = fetch_url(url, params=parameter, headers=header)
# content_type = response.headers["content-type"]

# try:
#     if content_type.startswith("application/json"):
#        data = response.json()
#     else: 
#        data = response.text
# except requests.exceptions.JSONDecodeError as error:
#     print(f"Json decode error: {error}")
# print(type(data))
# print(response.request.headers)
# print(dir(response.request))








