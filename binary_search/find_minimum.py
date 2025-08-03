nums = [3, 4, 5, 1, 2]

def solution(nums):
    s = 0
    e = len(nums) - 1
    mini = float('inf')
    while(s <= e):
        m = s + (e - s) // 2
        if(nums[m] < mini):
            mini = nums[m]
        elif(nums[s] <= mini <= nums[e]):
            e = m - 1
        else:
            s = m + 1

    return mini

nums = [4, 5, 6, 7, 0, 1, 2]
print(solution(nums))
