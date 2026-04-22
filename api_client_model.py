import requests
import json

class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint):
        url = self.base_url + endpoint

        response = requests.get(url, timeout=5)
        response.raise_for_status()

        return json.dumps(response.json(), indent=4)