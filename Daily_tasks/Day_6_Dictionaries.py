""" Bite-Sized DE Coding Task: API Signup Event Filter
Scenario:
Your ingestion script pulled a batch of raw signup events from an API as a list of dictionaries. 
Some fields have messy spacing and capitalization, and plan_price arrived as text. 
Marketing needs a quick summary of paid signups from Nigeria ("NG")—meaning the country is "NG" 
and the plan price is greater than 0.
Goal:
Create Daily_tasks/Day_6_Dictionaries.py in VS Code. 
Process signup_events so that:
Every qualifying user's ID is cleaned 
(uppercase, no extra spaces) 
and stored in a list called ng_paid_users.
You track the total revenue from those qualifying signups.
Your script prints the list of qualifying user IDs, 
how many users qualified, and the total revenue. """

signup_events = [
    {"user_id": "  usr_01 ", "country": " ng ", "plan_price": "25.00"},
    {"user_id": "usr_02", "country": "US", "plan_price": "50.00"},
    {"user_id": "  usr_03", "country": "NG  ", "plan_price": "0.00"},
    {"user_id": "usr_04  ", "country": "  Ng", "plan_price": "15.50"},
    {"user_id": "usr_05", "country": "UK", "plan_price": "30.00"}
]

ng_paid_users = []
total_revenue = 0

for s in signup_events:
    user_id_cleaned = s["user_id"].strip().lower()
    country_cleaned = s["country"].strip().upper()
    plan_price_cleaned = float(s["plan_price"].strip())

    if country_cleaned == "NG" and plan_price_cleaned > 0:
        ng_paid_users.append(user_id_cleaned)
        total_revenue += plan_price_cleaned
    
print(f"Nig Paid Users:{ng_paid_users}")
print(f"Total Nig paid users: {len(ng_paid_users)}")
print(f"Total Nig revenue:{total_revenue}")