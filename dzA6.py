ocenki = [50, 75, 90, 100, 60]
suma = 0

for i in ocenki:
    if i >= 80:
        suma += 1
        
print(f"Общее количество оценок не меньше 80: {suma}")