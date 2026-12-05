# Revision note:
# Inheritance allows a child class to reuse the parent class behavior.
# Here, UniversityBus inherits from Vehicle and adds bus-specific behavior.

class Vehicle:
    # Parent class: stores the general vehicle information.
    def __init__(self, vehicle_id, driver):
        self.vehicle_id = vehicle_id
        self.driver = driver

    def move(self):
        # All vehicles can move.
        print(f"{self.vehicle_id} is moving.")


class UniversityBus(Vehicle):
    # Child class: adds a route and bus-only action.
    def __init__(self, vehicle_id, driver, route):
        # super() calls the parent constructor to set vehicle_id and driver.
        super().__init__(vehicle_id, driver)
        self.route = route

    def open_doors(self):
        # This method is specific to buses.
        print(f"{self.vehicle_id} opens its passenger doors on the {self.route} route.")


if __name__ == "__main__":
    # Create one bus object to test both inherited and new behavior.
    bus = UniversityBus("UB-204", "Mr. Namu", "Main Campus")

    print("Vehicle behavior:")
    bus.move()

    print("\nBus-specific behavior:")
    bus.open_doors()
