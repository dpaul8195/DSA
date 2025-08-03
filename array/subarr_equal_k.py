# Not Solve
nums = [1]
target = 0

i = 0
j = 0
n = len(nums)
total = 0
count = 0
d = dict()
for i in range(n):
    if total - target in d:
        count = count + d[total - target]
    if total not in d:
        d[total] = 1
    else:
        d[total] += 1
    total += nums[i]
    

print(count)
