import config 
import requests

class DeadlockApi:
    def __init__(self):
        self.base_url = config.DEADLOCK_API_URL
        self.headers = {
            "Content-Type": "application/json"
        }

    async def get(self, endpoint: str):
        url = self.base_url + endpoint 
        response = requests.get(url, headers = self.headers)
        response.raise_for_status()
        return response.json()


