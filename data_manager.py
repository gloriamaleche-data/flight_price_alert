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

    #=====================UPDATE THE PRICE IN THE SPREADSHEET==========================
    def update_price(self, row_id, new_price):
        body = {
            'sheet1':{
                'lowestPrice': new_price
            }
        }
        response = requests.put(url=f"{self.sheety_endpoint}/{row_id}", headers=self.header, json=body)
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    x = DataManager()
    print(x.get_sheets_data())
