# Parent class
class Device:
    def __init__(self, brand):
        self.brand = brand

    def info(self):
        return f"Device brand: {self.brand}"

# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model):
        super().__init__(brand)   # call parent constructor
        self.model = model

    def call(self, number):
        return f"Calling {number} from {self.brand} {self.model}"

# --- Usage ---
phone = Smartphone("Samsung", "Galaxy S23")
print(phone.info())          # from parent
print(phone.call("123-456")) # from child
