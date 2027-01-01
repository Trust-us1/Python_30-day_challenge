"""
Day 21 - Challenge 2: Task Completion Report

Scenario:
A project manager wants to know how much of user 1's work is done.
Pull only user 1's tasks from the API, then report how many tasks
there are in total and how many are completed.

API endpoint:
https://jsonplaceholder.typicode.com/todos  (filter: userId = 1)

Each task looks like:
{"userId": 1, "id": 1, "title": "delectus aut autem", "completed": false}

Expected output:
Total tasks: 20
Completed: 11
"""
import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    params={"userId": 1},
    timeout=10
)
response.raise_for_status()
tasks = response.json()

completed = 0
for t in tasks:
    if t["completed"]:
        completed += 1

print(f"Total tasks: {len(tasks)}")
print(f"Completed: {completed}")
