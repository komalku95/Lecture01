numbers = []

while True:
    number = input('enter a number (press enter to quit): ')

    if number == "":
        break

    numbers.append(float(number))

numbers.sort(reverse=True)

print('five greatest numbers:')

for number in numbers[:5]:
        print(number)