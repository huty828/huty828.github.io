"""练习9.9：在本节最后一个 electric_car.py 版本中，给 Battery
类添加一个名为 upgrade_battery() 的方法。这个方法检查电
池容量，如果电池容量不是 65，就设置为 65。创建一辆电池容
量为默认值的电动汽车，调用方法 get_range()，然后对电池进
行升级，并再次调用 get_range()。你将看到这辆汽车的续航里
程增加了。"""


class Battery:
    """一次模拟电动汽车电池的简单尝试"""
    def __init__(self, battery_size=40):
        self.battery_size = battery_size
    def describe_battery(self):
        print(f"This car has a {self.battery_size}-kWh battery.")

    def get_range ( self ) :
        if self.battery_size == 40 :
            range = 150
        elif self.battery_size == 65:
            range = 225
        print ( f"This car can go about {range} miles on a full charge.")

    def upgrade_battery(self):
        if self.battery_size != 65 :
            self.battery_size = 65

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0
    def read_odometer(self):
        print(f"This car has {self.odometer_reading} miles on it.")

class ElectricCar(Car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battery()

my_leaf = ElectricCar('Nissan', 'leaf', 2024)
my_leaf.battery.get_range()
my_leaf.battery.upgrade_battery()
print('已升级电池。')
my_leaf.battery.get_range()
