class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours

    def display_details(self):
        return f"Smartphone Brand: {self.brand}, Model: {self.model}, Battery Life: {self.battery_life} hours"

    def check_battery(self):
        if self.battery_life > 0:
            return f"{self.model} has {self.battery_life} hours of battery left."
        else:
            return f"{self.model} needs to be charged."


class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery_life, gaming_mode):
        super().__init__(brand, model, battery_life)
        self.gaming_mode = gaming_mode  # True or False

    def display_details(self):
        base_details = super().display_details()
        return f"{base_details}, Gaming Mode: {'On' if self.gaming_mode else 'Off'}"


# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 14", 20)
    print(phone1.display_details())
    print(phone1.check_battery())

    gaming_phone = GamingSmartphone("Asus", "ROG Phone 5", 18, True)
    print(gaming_phone.display_details())
    print(gaming_phone.check_battery())
