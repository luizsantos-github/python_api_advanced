import requests
import json

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        timeout=5
    )

    response.raise_for_status()

    print(json.dumps(response.json(), indent=4))

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

except requests.exceptions.RequestException as e:
    print("General request error:", e)

