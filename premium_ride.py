from base_ride import Base_Ride


class PremiumRide(Base_Ride):
    def __init__(self, distance_km, base_rate=15.00, complimentary_snack="Croissant & Sparkling Water"):
        super().__init__(distance_km)
        self.__base_rate = base_rate
        self.__complimentary_snack = complimentary_snack

    def calculate_fare(self):
        return self.__base_rate + (self.distance_km * 3.00)

    def complete_ride(self):
        total_fare = self.calculate_fare()
        print("=== VIP RECEIPT ===")
        print(f"Total Fare: P{total_fare:.2f}")
        print(f"Complimentary Snack: {self.__complimentary_snack}")
