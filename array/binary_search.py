nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target = 23

n = len(nums)
m = 0

while( m <= n):
    i = int(m + (n - m) / 2)
    if(nums[i] == target):
        print(i)
        break
    elif(nums[i] > target):
        n = i - 1
    else:
        m = i + 1

