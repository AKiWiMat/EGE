from itertools import *
c = 0
for s in product('10234567', repeat = 12):
    number = ''.join(s)
    number = number.replace('1', '*').replace('3', '*').replace("5", "*").replace("7", "*")
    if number.count('*') == 3 and number.count("**") == 0:
        c += 1
        print(c)
print(c)
