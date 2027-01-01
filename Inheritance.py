
#SINGLE INHERITANCE
class Car:
    @staticmethod
    def start():
        print("Car Started..")


    @staticmethod
    def stop():
        print("Car Stopped.")

class ToyataCar(Car):
    def __init__(self,name):
        self.name = name

car1= ToyataCar("Fortuner")
car2= ToyataCar("Prius")

print(car1.start())

