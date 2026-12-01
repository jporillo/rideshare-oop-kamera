from abc import ABC, abstractmethod

class Base_Ride(ABC):
    @abstractmethod
    def __init__(self, distance_km: float):
        self.distance_km = distance_km
        self.is_completed = False

    def calculate_fare(self):
        pass

    def start_ride(self):
        pass

    def complete_ride(self):
        pass

Ride = Base_Ride
