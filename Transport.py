class Transport:
    def __init__(self, name, speed, capacity):
        self.name = name
        self.speed = speed
        self.capacity = capacity
    def info(self):
        return (self.name , self.speed , self.capacity)

class Car(Transport):
    def __init__(self,name,speed,capacity,fuel_type):
        super().__init__(name,speed,capacity)
        self.fuel_type = fuel_type

    def info(self):
        return f"{super().info()}, Тип топлива: {self.fuel_type}"

class Bus(Transport):
    def __init__(self, name, speed, capacity,  route_number):
        super().__init__(name, speed, capacity)
        self. route_number =  route_number

    def info(self):
        return f"{super().info()}, Номер маршрута: {self.route_number}"

class Bike(Transport):
    def __init__(self, name, speed, capacity, gear_count):
        super().__init__(name, speed, capacity)
        self.gear_count = gear_count

    def info(self):
        return f"{super().info()}, Количество передач: {self.gear_count}"





car1 = Car("Лада Vesta", 180, 5, "бензин")
bus1 = Bus("ГазЕль Next", 90, 35, 7)
bike1 = Bike("Stels Navigator", 30, 1, 10)

print(car1.info())
print(bus1.info())
print(bike1.info())