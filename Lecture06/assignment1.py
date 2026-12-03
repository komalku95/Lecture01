class Car:
    def __init__(self,registration_number,maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

my_car: car = Car('ABC-123', 142)

print('registration_number:', my_car.registration_number)
print('maximum_speed:', my_car.maximum_speed)
print('current_speed:', my_car.current_speed)
print('travelled_distance:', my_car.travelled_distance)