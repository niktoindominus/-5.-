nums = input("Введите список чисел через пробел: ")
nums  = nums.split( )
nums_int = []
summ = 0
for i in nums:
    nums_int.append(int(i))
    summ += int(i)
    
print(f"Список: {nums_int} \nЕго сумма: {summ}")