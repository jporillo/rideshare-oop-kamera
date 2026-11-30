from passenger import PassengerAccount
from driver import DriverAccount

passenger = PassengerAccount("Alex")
try:
    passenger.top_up_wallet(-100)
except ValueError as e:
    print(f"Blocked negative top-up: {e}")

try:
    passenger.pay_for_ride(50)
except ValueError as e:
    print(f"Blocked payment without funds: {e}")

passenger.top_up_wallet(200)
passenger.pay_for_ride(50)

driver = DriverAccount("Sam", "ABC-1234")
try:
    driver.add_rating(10.0)
except ValueError as e:
    print(f"Blocked 10-star rating: {e}")

driver.add_rating(4.5)
print(driver.get_rating_info())
