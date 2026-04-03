class Vehicle:
    def __init__(self, speed):
        self.speed = speed

    def move(self):
        print("Vehicle is moving at", self.speed, "km/h")

class Car(Vehicle):
    def __init__(self, brand, color, speed):
        super().__init__(speed)   # comes from Vehicle
        self.brand = brand
        self.color = color

    def show_info(self):
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Speed:", self.speed)

my_car = Car("Tesla", "Red", 120)
my_car = Car("Tesla", "Red", 120)

my_car.show_info()
my_car.move()
