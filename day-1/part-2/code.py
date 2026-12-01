my_input = open("input.txt", "r").read()

numbers = my_input.split("\n")
my_dict = {}
hight_number = 1

for number in numbers:
    if number not in my_dict:
        my_dict[number] = 1
    elif number in my_dict:
        my_dict[number] += 1

tries_dict = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))
tries_dict = reversed(tries_dict)

a = 0
for i in tries_dict:
    if a == 3:
        break
    else:
        hight_number = hight_number * int(i)
    a += 1

print(hight_number)
