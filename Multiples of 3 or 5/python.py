i = 0
for a in range(1,1000,1):
    if a % 3 == 0 or  a % 5 == 0:
        i = i + a
print(i)