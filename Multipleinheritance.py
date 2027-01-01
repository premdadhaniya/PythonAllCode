#MULTIPLE INHERITANCE
class Car:
    @staticmethod
    def start():
        print("Car Started..")


    @staticmethod
    def stop():
        print("Car Stopped.")

class ToyataCar(Car):
    def __init__(self, brand):
        super().__init__()
        self.brand = brand


class Fortuner(ToyataCar):
    def __init__(self, type):
        super().__init__("Toyota")
        self.type = type


car1 = Fortuner("Diesel")
car1.start()