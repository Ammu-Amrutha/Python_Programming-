color_list1 = ['red', 'green', 'blue', 'yellow']
color_list2 = ['green', 'yellow']

result = []

for color in color_list1:
    if color not in color_list2:
        result.append(color)

print("Colors not present:", result)
