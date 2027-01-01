"""
Day 21 - Challenge 1: Customer Profile Lookup

Scenario:
A support team needs a quick script that pulls customer #1's profile
from the company API and shows their name, email, and city. The script
should never hang, and should stop if the API returns an error.

API endpoint:
https://jsonplaceholder.typicode.com/users/1

Expected output:
Name: Leanne Graham
Email: Sincere@april.biz
City: Gwenborough
"""

import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/1",timeout=10)
data = response.json()
print(f"Name: {data["name"]}")
print(f"Email: {data["email"]}")
print(f"City: {data["address"]["city"]}")