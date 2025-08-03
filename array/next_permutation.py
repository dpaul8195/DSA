nums = [1, 3, 2]


n = len(nums)
i = n - 2
idx = -1
while(i >= 0):
    if(nums[i] < nums[i + 1]):
        idx = i
        break
    i -= 1

if(idx == -1):
    nums.reverse()

i = n - 1
while(i > idx):
    if(nums[i] > nums[idx]):
        nums[i], nums[idx] = nums[idx], nums[i]
        break
    i -= 1

start = idx + 1
end = n - 1

while(start <= end):
    nums[start], nums[end] = nums[end], nums[start]
    start += 1
    end -= 1

print(nums)
