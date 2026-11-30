from passenger import PassengerAccount
from driver import DriverAccount
from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher


def main():
    passenger = PassengerAccount("Kamera", 1000.0)
    driver = DriverAccount("Juan", "ABC-1234")

    print("--- Account Initialization ---")
    print(f"Passenger: {passenger.name} | Balance: php {passenger.get_balance():.2f}")
    driver.add_rating(5.0)
    print(driver.get_rating_info())
    print()

    ride1 = StandardRide(5.0)
    ride2 = StandardRide(12.5)
    ride3 = PremiumRide(8.0, "Chips and Water")
    ride4 = PremiumRide(15.0, "Pastries and Juice")

    friday_night_queue = [ride1, ride2, ride3, ride4]

    dispatcher = RideDispatcher()
    dispatcher.process_ride_queue(friday_night_queue)

    total_batch_fare = sum(ride.calculate_fare() for ride in friday_night_queue)
    passenger.pay_for_ride(total_batch_fare)
    print(f"Remaining Balance for {passenger.name}: php {passenger.get_balance():.2f}")


if __name__ == "__main__":
    main()
