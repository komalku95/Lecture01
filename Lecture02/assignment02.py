cabin = input('enter the cabin class:')

if cabin == 'LUX':
    print('Upper-deck cabin with a balcony.')
elif cabin == 'A':
    print('cabin above the car deck with a window.')
elif cabin == 'B':
    print('windowless cabin above the car deck.')
elif cabin == 'C':
    print('windowless cabin below the car deck.')

else:
    print('invalid cabin class:')
