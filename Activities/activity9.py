tup = input("Enter numbers separated by comma: ").split(",")
tup1 = []

for i in tup:
    if int(i) % 5 == 0:
        tup1.append(i)

print(tup1)