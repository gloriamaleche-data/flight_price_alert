import os
import requests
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
        response.raise_for_status()
        return response.json()

