import random

def dice():
    return random.randint(1,6)

number = 0
while number != 6:
    number = dice()
    print(number)