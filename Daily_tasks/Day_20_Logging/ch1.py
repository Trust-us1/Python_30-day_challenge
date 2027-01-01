"""
Day 20 - Challenge 1: Backup Job Logs

Scenario:
A backup script currently uses print(). The team wants it to use
logging instead, with each message showing its level. The disk
message is a warning; the others are normal progress.

Current script:
print("Backup started")
print("Disk is 85% full")
print("Backup finished")

Expected output:
INFO: Backup started
WARNING: Disk is 85% full
INFO: Backup finished
"""

import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

logging.info("Backup started")
logging.warning("Disk is 85% full")
logging.info("Backup finished")
