nums = [1,2,3,4,5,6,7,8,9]
reversed_nums = []

for i in range(len(nums)-1, -1, -1):
    reversed_nums.append(nums[i])
    
print(reversed_nums)
