my_dict = {'a': 5, 'b': 2, 'c': 8, 'd': 1}

asc = dict(sorted(my_dict.items()))
desc = dict(sorted(my_dict.items(), reverse=True))

print("Ascending order:", asc)
print("Descending order:", desc)
