""" Bite-Sized DE Coding Task: Reusable Payment Cleaner
Scenario:
Your checkout pipeline ingests raw payment records as a list of dictionaries. To keep your main loop clean and modular, you need to separate the cleaning logic into its own reusable function before filtering and summarizing the batch.

Finance wants a summary of all valid NGN payments (currency is "NGN" and amount is greater than 0).

Input Data:

Python
raw_payments = [
    {"merchant_id": "  mch_01 ", "currency": " ngn ", "amount": "15000.00"},
    {"merchant_id": "MCH_02", "currency": "USD", "amount": "50.00"},
    {"merchant_id": "mch_03 ", "currency": "NGN", "amount": "0.00"},
    {"merchant_id": "  mch_01", "currency": " Ngn ", "amount": "5500.50"},
    {"merchant_id": "MCH_04 ", "currency": "ngn ", "amount": "-200.00"},
    {"merchant_id": "  mch_05 ", "currency": "NGN", "amount": "12000.00"}
]

Goal:
Create Daily_tasks/Day_9_Functions.py in VS Code.

Define a function named clean_payment(record) that takes a single raw payment dictionary, cleans merchant_id (uppercase, no extra spaces), currency (uppercase, no extra spaces), and amount (numeric float), and returns a new cleaned dictionary. Loop through raw_payments, call clean_payment() on each record, and filter for valid "NGN" payments with an amount greater than 0.

Track the unique qualifying merchant IDs, the total count of valid NGN payments, and the total NGN revenue, then print the summary."""

raw_payments = [
    {"merchant_id": "  mch_01 ", "currency": " ngn ", "amount": "15000.00"},
    {"merchant_id": "MCH_02", "currency": "USD", "amount": "50.00"},
    {"merchant_id": "mch_03 ", "currency": "NGN", "amount": "0.00"},
    {"merchant_id": "  mch_01", "currency": " Ngn ", "amount": "5500.50"},
    {"merchant_id": "MCH_04 ", "currency": "ngn ", "amount": "-200.00"},
    {"merchant_id": "  mch_05 ", "currency": "NGN", "amount": "12000.00"}
]

# 1. Define the reusable cleaning function
def clean_payment(record):
    return {
        "merchant_id": record["merchant_id"].strip().upper(),
        "currency": record["currency"].strip().upper(),
        "amount": float(record["amount"].strip())
    }

unique_merchants = set()
valid_ngn_count = 0
total_ngn_revenue = 0

for raw in raw_payments:
    cleaned = clean_payment(raw)

    if cleaned["currency"] == "NGN" and cleaned["amount"] > 0:
        unique_merchants.add(cleaned["merchant_id"])
        valid_ngn_count += 1
        total_ngn_revenue += cleaned["amount"]

print(f"Unique valid NGN merchants: {unique_merchants}")
print(f"Total valid NGN payments: {valid_ngn_count}")
print(f"Total NGN revenue: {total_ngn_revenue}")