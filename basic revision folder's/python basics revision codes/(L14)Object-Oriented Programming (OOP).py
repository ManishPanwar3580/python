class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def show_info(self):
        print("Brand:", self.brand)
        print("Color:", self.color)

# Creating an object
my_car = Car("Tesla", "Red")
my_car.show_info()