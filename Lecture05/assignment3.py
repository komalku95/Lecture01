def get_sum(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total

my_list = [4,7,10,5,8]
result = get_sum(my_list)
print('sum is:',result)
