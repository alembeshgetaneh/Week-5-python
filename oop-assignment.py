# 📱 Personalized OOP Assignment - Alembesh Getaneh

# Assignment 1: Design Your Own Class
# Let's create a class representing a FintechApp for SACCOs

class FintechApp:
    # Constructor to initialize each app with unique attributes
    def __init__(self, name, users, version):
        self.name = name
        self.users = users
        self.version = version

    # Method to display app info
    def info(self):
        return f"{self.name} v{self.version} has {self.users} active users."

    # Method to simulate transaction
    def transaction(self, amount):
        return f"Processed a transaction of {amount} ETB."

# Inheritance example: MobileApp inherits from FintechApp
class MobileApp(FintechApp):
    def __init__(self, name, users, version, os):
        super().__init__(name, users, version)  # Call parent constructor
        self.os = os  # Operating system attribute

    # Method overriding to include OS in info
    def info(self):
        return f"{self.name} v{self.version} ({self.os}) has {self.users} active users."

# Test objects
app1 = FintechApp("Chromepay Web", '37K', "1.2.0")
app2 = MobileApp("Chromepay Mobile", '10k', "2.1.5", "Android")

print(app1.info())
print(app1.transaction('9M'))
print(app2.info())
print(app2.transaction('10k'))


# Activity 2: Polymorphism Challenge
# Different Vehicles with the same action move()

class Vehicle:
    def move(self):
        pass  # Generic method, to be overridden

class Car(Vehicle):
    def move(self):
        return "Driving on the road 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying in the sky ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing on water ⛵"

# Testing polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
