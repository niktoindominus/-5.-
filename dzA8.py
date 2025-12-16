nums = [10,20,30,40,50]
nums1 = []

for i in nums:
    nums1.append(i**2)
nums.clear()
nums.extend(nums1)    

print(nums)