class FlightData:
    def __init__(self, price = "N/A", origin_airport = "N/A", destination_airport = "N/A", out_date = "N/A", return_date = "N/A"):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date

    @staticmethod
    def find_cheapest_flight(data, return_date):
        if data is None or (not data.get("best_flights") and not data.get("other_flights")):
            print("No available flights")
            return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")

        all_flights = data.get("best_flights", []) + data.get("other_flights", [])

        first_flight = all_flights[0]
        try:
            lowest_price = first_flight["price"]
        except KeyError:
            lowest_price = "N/A"
        origin = first_flight["flights"][0]["departure_airport"]["id"]
        destination = first_flight["flights"][0]["arrival_airport"]["id"]
        out_date = first_flight["flights"][0]["departure_airport"]["time"].split(" ")[0]

        cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date)

        for flight in all_flights:
            try:
                price = flight["price"]
            except KeyError:
                continue
            if price < lowest_price:
                lowest_price = price
                origin = flight["flights"][0]["departure_airport"]["id"]
                destination = flight["flights"][0]["arrival_airport"]["id"]
                out_date = flight["flights"][0]["departure_airport"]["time"].split(" ")[0]
                cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date)
                print(f"Lowest price to {destination} is USD {lowest_price}")

        return cheapest_flight