from datetime import datetime, timedelta, timezone
import jwt
import requests

headers = {
    "Authorization" : "Bearer abc123"
}
url = "http://127.0.0.1:8000/protected"
response = requests.get(url, headers=headers, timeout=5)

print(response.status_code)
print(response.json())










payload = {
        "user_id" : 25,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=1),
        "iss": "https://auth.example.com",
        "aud": "billing-api"
    }
secret_key = "my_super_secret_key_for_learning_2026"
token = jwt.encode(payload, secret_key, algorithm="HS256")

# print(jwt.decode(
#     token, 
#     secret_key, 
#     algorithms=["HS256"],
#     issuer = "https://auth.example.com",
#     audience = "library-api"
#     ))







