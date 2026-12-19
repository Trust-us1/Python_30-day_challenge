""" A transport company exported today's trip records. Some of them are broken: fares typed as text, missing fares, and a refund that was wrongly entered as a negative fare. A negative fare counts as bad data. Finance wants a summary of the paid trips, and a note of every bad record with the reason it was rejected.

Expected output:
Problem with Halima: fare cannot be negative
Problem with Yusuf: 'fare'
Problem with Zainab: could not convert string to float: 'N/A'
Paid passengers: ['Chika', 'Emeka', 'Obi']
Total fares: 3250.5
Skipped: 3 """

trips = [
    {"passenger": "Chika",  "fare": "1500"},
    {"passenger": "Emeka",  "fare": "750.50"},
    {"passenger": "Halima", "fare": "-200"},
    {"passenger": "Yusuf"},
    {"passenger": "Zainab", "fare": "N/A"},
    {"passenger": "Obi",    "fare": "1000"},
]

trips = [
    {"passenger": "Chika",  "fare": "1500"},
    {"passenger": "Emeka",  "fare": "750.50"},
    {"passenger": "Halima", "fare": "-200"},
    {"passenger": "Yusuf"},
    {"passenger": "Zainab", "fare": "N/A"},
    {"passenger": "Obi",    "fare": "1000"},
]

paid_passengers = []
total_fares = 0
skipped = 0

for t in trips:
    try:
        fare = float(t["fare"])
        if fare < 0:
            raise ValueError("fare cannot be negative")
        paid_passengers.append(t["passenger"])   # fixed: added
        total_fares += fare

    except (ValueError, KeyError) as e:
        print(f"Problem with {t['passenger']}: {e}")   # fixed: single quotes
        skipped += 1

print(f"Paid passengers: {paid_passengers}")   # fixed: space after colon
print(f"Total fares: {total_fares}")
print(f"Skipped: {skipped}")