nums = [-1,0,3,5,9,12]
target = 9

n = len(nums)

s = 0
e = n - 1
i = s + (e - s) // 2
idx = -1
while(i >= 0 and i < n):
    if(nums[i] == target):
        print(i)
        break
    elif(nums[i] > target):
        e = i - 1
    else:
        s = i + 1

    i = s + (e - s) // 2
