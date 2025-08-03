nums = [1, 2, 1, 3]
k = 3

def solution(nums, k):
    def sol(curr, s, total):
        if s == len(nums):
            if(total == k):
                result.append(curr.copy())
                return
            return
        
        curr.append(nums[s])
        total += nums[s]
        sol(curr, s + 1, total)
        curr.pop()
        total -= nums[s]
        sol(curr, s + 1, total)
    
    result = []
    sol([], 0, 0)
    print(result)

solution(nums, k)