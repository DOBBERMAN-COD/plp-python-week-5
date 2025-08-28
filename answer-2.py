class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Bird(Vehicle):
    def move(self):
        print("Flapping wings 🐦")

# Demonstration
def main():
    vehicles = [Car(), Plane(), Bird()]
    for vehicle in vehicles:
        vehicle.move()

if __name__ == "__main__":
    main()
