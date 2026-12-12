import math

i = round(math.sqrt(600851475143))

a = True
while a:
    if i % 2 != 0 and i % 3 != 0 and i % 5 != 0 and i % 7 != 0 and 600851475143 % i == 0:
        print("Answer: ", i)
        a = False
    else: i -= 1