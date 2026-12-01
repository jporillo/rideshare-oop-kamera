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


# Retain the original class name for callers that import it directly.
Ride = Base_Ride