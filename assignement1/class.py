# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = 100  # default battery level

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... ")

    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is now fully charged ")

    def use_storage(self, size):
        if size <= self.storage:
            self.storage -= size
            print(f"Used {size}GB storage. Remaining: {self.storage}GB ")
        else:
            print("Not enough storage!")


# Child class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    def play_game(self, game):
        if self.battery > 20:
            self.battery -= 20
            print(f"Playing {game} on {self.brand} {self.model} 🎮 (GPU: {self.gpu})")
        else:
            print("Battery too low! Please charge ")


# Example usage
phone1 = Smartphone("Samsung", "S23", 128)
phone1.call("0712345678")
phone1.use_storage(10)

gaming_phone = GamingPhone("Asus", "ROG Phone 6", 256, "Adreno 730")
gaming_phone.play_game("Call of Duty Mobile")
gaming_phone.charge()
