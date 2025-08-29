# Parent class
class Vehicle:
    def move(self):
        print("Moving...")

# Child classes with different move() behavior
class Car(Vehicle):
    def move(self):
        print("Driving ")

class Plane(Vehicle):
    def move(self):
        print("Flying ")

class Boat(Vehicle):
    def move(self):
        print("Sailing ")

# --- Usage ---
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Same method name, different outputs
