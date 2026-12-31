class Vehicle:
    def brand(self):
        print("new brand")


class Bike(Vehicle):
    def brand(self):
        print("Royal Enfield")


class Car(Vehicle):
    def brand(self):
        print("BMW")


v1 = Bike()
v2 = Car()

v1.brand()
v2.brand()
