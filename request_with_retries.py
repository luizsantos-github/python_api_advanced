import requests
import time

url = "https://jsonplaceholder.typicode.com/posts"

for attempt in range(3):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        print("Success")
        break
    except Exception:
        print("Retrying...")
        time.sleep(2)