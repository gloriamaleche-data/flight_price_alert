import os
import data_manager
import flight_search
from dotenv import load_dotenv
from pprint import pprint
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta
from requests_cache import DO_NOT_CACHE, CachedSession

#=============LOAD ENVIRONMENT VARIABLES===================
load_dotenv()

#============CACHE ONLY REQUESTS FROM THE FLIGHT DATA======
serp_url = os.getenv("SERPAPI_ENDPOINT")
urls_expire_after = {
    serp_url: 3600,
    "*": DO_NOT_CACHE
}
session = CachedSession(cache_name="flight_cache", urls_expire_after=urls_expire_after)

#=================SET THE DATES============================
tomorrow = date.today() + timedelta(days=1)
six_months_from_today = date.today() + relativedelta(months=6)



flight = flight_search.FlightSearch()
pprint(flight.check_flights("NBO", "MBA", "2026-12-12", "2026-12-18"))





#sheet_data = data_manager.DataManager()
#pprint(sheet_data.get_sheets_data())
