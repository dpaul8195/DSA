def solution(nums, target):
    s = 0
    e = len(nums) - 1

    while(s <= e):
        m = s + (e -s) // 2
        if(nums[m] == target):
            return True
        if(nums[s] == nums[m] == nums[e]):
            s += 1
            e -= 1
        elif(nums[s] <= nums[m]):
            if(nums[s]<= target < nums[m]):
                e = m - 1
            else:
                s = m + 1
        else:
            if(nums[m] < target <= nums[e]):
                s = m + 1
            else:
                e = m - 1
    
    return False

nums = [2,5,6,0,0,1,2]
target = 3

print(solution(nums, target))
