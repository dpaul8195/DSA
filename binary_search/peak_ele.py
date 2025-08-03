def solution(nums):
    s = 0
    e = len(nums) - 1

    while(s < e):
        m  = s + (e - s) // 2

        if(nums[m] < nums[m + 1]):
            s = m + 1
        else:
            e = m
        
    
    return e

nums = [2, 4, 1, 2, 3]
print(solution(nums))

def solution2(nums):
    
    n = len(nums)
    if(n == 1):
        return nums[0]
    if(nums[0] > nums[1]):
        return nums[0]
    if(nums[n - 1] > nums[n - 2]):
        return nums[e]

    s = 1
    e = n - 2
    while(s <= e):
        m = s + (e - s) // 2

        if(nums[m] > nums[m + 1] and nums[m] > nums[m - 1]):
            return nums[m]
        elif(nums[m] > nums[m + 1]):
            e = m
        else:
            s = m + 1
