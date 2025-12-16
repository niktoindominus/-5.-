nums = []

for i in range(1,6):
    n = int(input(f"Введите {i} число: "))
    nums.append(n)
    
print(f"Среднее значение списка равняется: {sum(nums) / len(nums)}")