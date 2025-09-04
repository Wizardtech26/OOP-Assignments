# Activity 2: Polymorphism Challenge 🎭
# Vehicles with the same move() method but different implementations.

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement this method")


class Car(Vehicle):
    def move(self):
        return "Driving 🚗"


class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"


class Boat(Vehicle):
    def move(self):
        return "Sailing 🛥️"


class Bicycle(Vehicle):
    def move(self):
        return "Pedaling 🚴"


# Test polymorphism
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat(), Bicycle()]

    for v in vehicles:
        print(v.move())
