import random
number_of_dice = int(input('how many dice to roll?'))
total = 0
for i in range(number_of_dice):
    roll = random.randint(1,6)
    total = total + roll
    print ('the sum is',total)
