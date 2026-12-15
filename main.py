import os
from data_manager import DataManager
from flight_data import FlightData
from flight_search import FlightSearch
from notification_manager2 import NotificationManager2
from dotenv import load_dotenv
from pprint import pprint
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta
from requests_cache import DO_NOT_CACHE, CachedSession

sheets = DataManager()
search = FlightSearch()
flight_prices = FlightData()
notify = NotificationManager2()
#=============LOAD ENVIRONMENT VARIABLES===================
load_dotenv()
#============CACHE ONLY REQUESTS FROM THE FLIGHT DATA======
serp_url = os.getenv("SERPAPI_ENDPOINT")
urls_expire_after = {
    serp_url: 3600,
    "*": DO_NOT_CACHE
}
session = CachedSession(cache_name="flight_cache", urls_expire_after=urls_expire_after)

#=================SET DATES============================
tomorrow = date.today() + timedelta(days=1)
six_months_from_today = date.today() + relativedelta(months=6)

sheet_data = sheets.get_sheets_data()
origin_city_iata = "NBO"

customer_emails = sheets.get_customer_emails()
for destination in sheet_data:
    print(f'Getting flights for {destination["city"]}....')
    data = search.check_flights(origin_city_iata, destination["iataCode"], tomorrow, six_months_from_today)
    cheapest_flight = flight_prices.find_cheapest_flight(data, six_months_from_today)
    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["lowestPrice"]:
        pprint(f"A lower price has been found to {destination["city"]}!")
        sheets.update_price(destination["id"], cheapest_flight.price)

        #notify.send_whatsapp(message=f"Low price alert! Only USD{cheapest_flight.price} to fly from {origin_city_iata} to {destination['iataCode']},"
                                              #f" on {tomorrow} until {six_months_from_today}")
        for email in customer_emails:
            notify.send_email(email_address = email, message=f"Low price alert! Only USD{cheapest_flight.price} to fly from {origin_city_iata} to {destination['iataCode']},"
                                              f" on {tomorrow} until {six_months_from_today}")
    else:
        print(f"Oops! No updates here. Current price in sheets: {destination['lowestPrice']}, price in google flights: {cheapest_flight.price}")
