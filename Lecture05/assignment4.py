def only_even(numbers):
    even_list =[]
    for n in numbers:
        if n % 2 == 0:
            even_list.append(n)
    return even_list

my_list = [2,3,6,7,9,8]
new_list = only_even(my_list)

print('original list:',my_list)
print('even numbers:',new_list)