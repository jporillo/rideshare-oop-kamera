class PremiumRide:
    def __init__(self, passenger, driver, distance_km, base_fare=50.0, per_km_rate=25.0, surcharge=100.0):
        self.passenger = passenger
        self.driver = driver
        self.distance_km = distance_km
        self.base_fare = base_fare
        self.per_km_rate = per_km_rate
        self.surcharge = surcharge

    def calculate_fare(self):
        return self.base_fare + (self.distance_km * self.per_km_rate) + self.surcharge

    def process_ride(self):
        fare = self.calculate_fare()
        self.passenger.pay_for_ride(fare)
        print(f"Premium ride completed for {self.passenger.name} with {self.driver.name} ({self.distance_km} km) - Total Fare: P{fare:.2f}")
