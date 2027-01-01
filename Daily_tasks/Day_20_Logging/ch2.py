"""
Day 20 - Challenge 2: Server Temperature Monitor

Scenario:
A data centre checks its servers' temperatures. Below 70 is normal,
70 to 89 is high (a warning), and 90 or above is critical (an error).
Log one message per server at the right level.

Input:
servers = [
    {"name": "server-1", "temp": 55},
    {"name": "server-2", "temp": 78},
    {"name": "server-3", "temp": 92},
    {"name": "server-4", "temp": 64},
]

Expected output:
INFO | server-1 temperature 55 is normal
WARNING | server-2 temperature 78 is high
ERROR | server-3 temperature 92 is critical
INFO | server-4 temperature 64 is normal
"""

import logging

logging.basicConfig(level=logging.INFO)

servers = [
    {"name": "server-1", "temp": 55},
    {"name": "server-2", "temp": 78},
    {"name": "server-3", "temp": 92},
    {"name": "server-4", "temp": 64},
]

for s in servers:
    if s["temp"] < 70:
        logging.info(f"{s["name"]} temperature {s["temp"]} is normal")
        
    elif s["temp"] >= 70 and s["temp"] < 90:
        logging.warning(f"{s["name"]} temperature {s["temp"]} is high")
    
    else:
        logging.error(f"{s["name"]} temperature {s["temp"]} is critical")