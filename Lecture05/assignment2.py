def convert(gallons):
    return gallons * 3.785

gallons = float(input('enter gallons:'))
while gallons >= 0:
    liters = convert(gallons)
    print('liters:', liters)
    gallons = float(input('enter gallons:'))
