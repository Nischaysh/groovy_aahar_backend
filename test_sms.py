import requests

url = "http://192.168.0.109:8082/"

headers = {
    "Authorization": "1eb7edd7-fd04-4d0f-a2f6-4cbd4c7eecd1",
    "Content-Type": "application/json"
}

data = {
    "to": "+916306369121",
    "message": "Hello from Python"
}

r = requests.post(url, json=data, headers=headers)

print("Status:", r.status_code)
print("Response:", r.text)