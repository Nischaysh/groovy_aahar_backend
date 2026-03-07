import pandas as pd
import requests
import time

# API details from your working file
url = "http://192.168.0.115:8082/"

headers = {
    "Authorization": "fd670971-b8c7-4c5c-bb06-38a931c6a01a",
    "Content-Type": "application/json"
}

# SMS template
SMS_TEMPLATE = """
Hi {name},

Thank you for visiting the Groovy booth at AAHAR Expo.

Our team will contact you soon to discuss opportunities.

Explore Groovy:
https://qr.drinkgroovy.com

WhatsApp us:
https://wa.me/919289140400

- Team Groovy 
"""

data = pd.read_csv("contacts.csv")

for index, row in data.iterrows():

    name = row["name"]
    phone = row["phone"]

    message = SMS_TEMPLATE.format(name=name)

    payload = {
        "to": phone,
        "message": message
    }

    try:
        r = requests.post(url, json=payload, headers=headers)

        print(f"SMS sent to {name} ({phone}) | Status: {r.status_code}")

    except Exception as e:
        print(f"Failed for {name} ({phone}) | Error:", e)

    time.sleep(5)   # delay to avoid SIM blocking