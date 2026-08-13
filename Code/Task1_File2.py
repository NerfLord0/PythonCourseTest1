class Vehicle:
    total_vehicles = 0

    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

        Vehicle.total_vehicles += 1

    def start(self):
        print(self.brand, "vehicle is starting")

    def move(self):
        print(self.brand, "is moving")


class Car(Vehicle):

    def __init__(self, brand, year, speed):
        super().__init__(brand, year)

        self.speed = speed

    def start(self):
        super().start()

        message = "Engine started successfully"

        self.status = "Running"

        print(message)
        print("Car status:", self.status)

    def move(self):
        print(self.brand, "is driving on the road")

    def __add__(self, other):
        return self.speed + other.speed


vehicle1 = Vehicle("Four-Wheeler", 2020)
car1 = Car("BMW", 2024, 200)
car2 = Car("Audi", 2023, 180)

car1.start()
car2.start()

vehicle1.move()   
car1.move()     
car2.move()     

total_speed = car1 + car2

print("Combined speed:", total_speed)


print("Brand:", car1.brand)
print("Year:", car1.year)
print("Status:", car1.status)

print("Brand:", car2.brand)
print("Year:", car2.year)
print("Status:", car2.status)

print("Total vehicles:", Vehicle.total_vehicles)