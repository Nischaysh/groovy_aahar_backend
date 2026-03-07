import requests

url = "http://192.168.0.115:8082/"

headers = {
    "Authorization": "fd670971-b8c7-4c5c-bb06-38a931c6a01a",
    "Content-Type": "application/json"
}

# Person details
name = "Rishabh"
phone = "+916306369121"

# SMS Template
SMS_TEMPLATE = f"""Hi {name},

Groovy Aahar is now serving fresh meals in your area.

View our website:
https://qr.drinkgroovy.com

Or order on WhatsApp:
https://wa.me/919289140400
"""

# Generate final message
message = SMS_TEMPLATE.format(name=name)

data = {
    "to": phone,
    "message": message
}

r = requests.post(url, json=data, headers=headers)

print("Status:", r.status_code)
print("Response:", r.text)