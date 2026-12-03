class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_speed):
        self.current_speed += change_speed
        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
         self.travelled_distance += self.current_speed * hours

my_car = Car('ABC-123', 142)

my_car.travelled_distance = 2000
my_car.accelerate(60)
my_car.drive(1.5)

print('travelled distance:', my_car.travelled_distance)