nums = [2, 0, 2, 1, 1, 0]

# i = 0
# j = 0
# n = len(nums)
# while(j < n):
#     if nums[j] == 0:
#         nums[i], nums[j] = nums[j], nums[i]
#         i += 1
#     j +=1

# j = i + 1
# while j < n:
#     if nums[j] == 1:
#         nums[i], nums[j] = nums[j], nums[i]
#         i += 1
#     j += 1

# j = i + 1
# while j < n:
#     if nums[j] == 2:
#         nums[i], nums[j] = nums[j], nums[i]
#         i += 1
#     j += 1

nums = [2, 0, 2, 1, 1, 0]
start = 0
mid = 0
end = len(nums) - 1

while(mid <= end):
    if(nums[mid] == 0):
        nums[start], nums[mid] = nums[mid], nums[start]
        start += 1
        mid +=1
    elif(nums[mid] == 2):
        nums[end], nums[mid] = nums[mid], nums[end]
        end -= 1
    else:
        mid +=1


print(nums)
