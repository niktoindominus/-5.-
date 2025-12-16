strock = input("Введите строку: ")
strock1 = strock.split()
strock1 = tuple(strock1)

summ = 0

for i in strock1:
    if strock1.count(i) == 1:
        summ += 1
strock = tuple(strock)

print(summ)