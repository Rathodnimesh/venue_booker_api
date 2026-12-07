
import urllib.request
import urllib.parse
import urllib.error
import json

# Get token
url = "http://127.0.0.1:8000/api/token/"

data = urllib.parse.urlencode({
    "username": "API_USERNAME",
    "password": "API_PASSWORD"
}).encode()

request = urllib.request.Request(url, data=data)

response = urllib.request.urlopen(request)
token_data = json.loads(response.read().decode())

token = token_data["token"]

print("Token:", token)


# Correct token test
api_url = "http://127.0.0.1:8000/api/venues/"

headers = {
    "Authorization": f"Token {token}"
}

request = urllib.request.Request(api_url, headers=headers)

try:
    response = urllib.request.urlopen(request)
    print("Correct Token Status:", response.status)

except urllib.error.HTTPError as error:
    print("Correct Token Status:", error.code)


# Wrong token test
headers = {
    "Authorization": "Token wrongtoken123"
}

request = urllib.request.Request(api_url, headers=headers)

try:
    response = urllib.request.urlopen(request)
    print("Wrong Token Status:", response.status)

except urllib.error.HTTPError as error:
    print("Wrong Token Status:", error.code)
