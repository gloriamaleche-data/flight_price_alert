import os
import requests
from dotenv import load_dotenv

load_dotenv()

class DataManager:
    def __init__(self):
        self.sheety_endpoint = os.getenv("GOOGLE_SHEETS_ENDPOINT")
        self.sheety_token = os.getenv("GOOGLE_SHEETS_AUTH_TOKEN")
        self.header = {'Authorization': f'Bearer {self.sheety_token}'}

    def get_sheets_data(self):
        response = requests.get(url=self.sheety_endpoint, headers=self.header)
        response.raise_for_status()
        return response.json()['sheet1']