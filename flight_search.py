import os
import requests
from pprint import pprint
from dotenv import load_dotenv

load_dotenv()
SERP_URL = os.getenv("SERPAPI_ENDPOINT")

class FlightSearch:
    def __init__(self):
        self._serp_key = os.getenv("SERPAPI_KEY")

    def check_flights(self, origin_city_code, destination_city_code, from_date, to_date):
        parameters = {
            "engine": "google_flights",
            "departure_id": origin_city_code,
            "arrival_id": destination_city_code,
            "outbound_date": from_date,
            "return_date": to_date,
            "type": 1,
            "api_key": self._serp_key
        }
        response = requests.get(SERP_URL, params=parameters)
        if response.status_code != 200:
            print(f"check_flights() response error code: {response.status_code}")
            return None
        data = response.json()

        if 'error' in response.json():
            print(f"API retrieval error: {data['error']}")
            return None

        return data

if __name__ == "__main__":
    search = FlightSearch()
    pprint(search.check_flights("NBO", "KIS", "2026-12-15", "2027-06-14"))

