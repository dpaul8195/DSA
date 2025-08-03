nums = [1, 2, 3, 4, 5, 6, 7]

y = nums[0]
for i in range(len(nums) - 1):
    x = nums[i]
    nums[i] = nums[i + 1]

nums[len(nums) - 1] = y

print(nums)
