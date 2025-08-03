nums = [3, 2, 4]
target = 6

d = dict()

for i in range(len(nums)):
    remains = target - nums[i]
    if(remains in d):
        print([i, d[remains]])
    d[nums[i]] = i