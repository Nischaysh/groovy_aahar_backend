import pandas as pd
import requests
import time

API_URL = "http://192.168.1.20:9090/send"

data = pd.read_csv("contacts.csv")

for index, row in data.iterrows():
    phone = row['phone']
    message = row['message']

    params = {
        "phone": phone,
        "text": message
    }

    try:
        r = requests.get(API_URL, params=params)
        print("SMS sent to:", phone)
    except:
        print("Failed:", phone)

    time.sleep(5)   # delay to avoid SIM blocking