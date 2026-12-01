""" Bite-Sized DE Coding Task: Unique Paying Customers

Scenario:
Your billing pipeline ingested today's raw payment events as a list of dictionaries. 
Because a customer can make multiple purchases in the same day, the same customer_id can appear more than once. 
Finance wants to know how many unique customers completed a "success" payment of $20.00 or more, along with the combined revenue from all qualifying payments.

Goal:
Create Daily_tasks/Day_7_Sets.py in VS Code. 
Process payment_events so that:

Every qualifying customer's ID is cleaned (uppercase, no extra spaces) and stored in a set called unique_customers.

You track the total revenue across all qualifying payments (even if the same customer paid twice).

Your script prints the set of unique customer IDs, the count of unique customers, and the total qualifying revenue."""

payment_events = [
    {"customer_id": "  cust_101 ", "status": " SUCCESS ", "amount": "45.00"},
    {"customer_id": "CUST_102", "status": "failed", "amount": "100.00"},
    {"customer_id": "cust_101  ", "status": "success", "amount": "25.50"},
    {"customer_id": "  cust_103", "status": "Success  ", "amount": "15.00"},
    {"customer_id": "  CUST_104 ", "status": "SUCCESS", "amount": "20.00"},
    {"customer_id": "cust_104", "status": "success", "amount": "30.00"}
]

unique_customers = set()
total_qualifying_revenue = 0

for p in payment_events:
    customer_id_cleaned = p["customer_id"].strip().upper()
    status_cleaned = p["status"].strip().lower()
    amount_cleaned = float(p["amount"].strip())
    
    if  status_cleaned == "success" and amount_cleaned >= 20:
        unique_customers.add(customer_id_cleaned)
        total_qualifying_revenue += amount_cleaned

print(f"Unique Customers: {unique_customers}")
print(f"Number of Unique Customers: {len(unique_customers)}")
print(f"Total Qualifying Revenue: {total_qualifying_revenue}")
        
        