import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

PAYSTACK_SECRET = str(os.getenv('PAYSTACK_SECRET'))

def checkout(email, amount):
    url = 'https://api.paystack.co/transaction/initialize'
    headers = {
        'Authorization': f"Bearer {PAYSTACK_SECRET}",
        "Content-Type": "application/json"
    }
    data = {
        "email": email,
        "amount": amount * 100
    }
    response = requests.post(url, headers=headers, data=json.dumps(data))
    if response.status_code == 200:
        data = response.json()
        url = data['data']['authorization_url']
        reference = data['data']['reference']
        return {
            "auth_url": url,
            "reference": reference
        }
    else:
        print(response.json())