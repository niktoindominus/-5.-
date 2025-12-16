studenti = [("Dias", [90, 80, 75]), ("Aruzhan", [100, 95]), ("Madina", [70, 85, 90])]

for i, n in studenti:
    print(f"Средний бал студента {i} равен {sum(n)//len(n)}")