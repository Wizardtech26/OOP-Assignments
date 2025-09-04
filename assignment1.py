# Assignment 1: Design Class! 🏗️
# Smartphone class with attributes, methods, constructor, and inheritance.

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def call(self, number):
        return f"{self.brand} {self.model} is calling {number}..."

    def charge(self, percent):
        return f"{self.brand} {self.model} charged to {percent}%."

    def info(self):
        return f"{self.brand} {self.model} | {self.storage}GB | {self.battery}mAh"


# Subclass with inheritance and polymorphism
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    # Overriding info method (polymorphism)
    def info(self):
        return (super().info() +
                f" | Cooling System: {self.cooling_system}")

    # Extra method
    def play_game(self, game):
        return f"{self.brand} {self.model} is playing {game} with ultra graphics!"


# Test objects
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "Galaxy S24", 256, 5000)
    phone2 = GamingSmartphone("Asus", "ROG Phone 7", 512, 6000, "Vapor Chamber")

    print(phone1.info())
    print(phone1.call("0712345678"))
    print(phone2.info())
    print(phone2.play_game("Call of Duty Mobile"))
