from base_ride import Base_Ride


class PremiumRide(Base_Ride):
    def __init__(self, distance_km, complimentary_snack="Croissant & Sparkling Water"):
        super().__init__(distance_km)
        self.__base_rate = 15.00
        self.__complimentary_snack = complimentary_snack

    def calculate_fare(self):
        return self.__base_rate + (self.distance_km * 3.00)

    def start_ride(self):
        print(f"Starting Premium Ride for {self.distance_km} km.")

    def complete_ride(self):
        self.is_completed = True
        total_fare = self.calculate_fare()
        print("=== VIP RECEIPT ===")
        print(f"Total Fare: P{total_fare:.2f}")
        print(f"Complimentary Snack: {self.__complimentary_snack}")
