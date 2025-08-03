nums = [1, 2, 1, 3]
k = 3

def solution(nums, k):
    
    def sol(curr, s, total):
        if s == len(nums):
            if total == k:
                print(curr)
                return True
            else:
                return False
        
        curr.append(nums[s])
        total += nums[s]
        if(sol(curr, s + 1, total) == True):
            return True
        curr.pop()
        total -= nums[s]
        if(sol(curr, s + 1, total) == True):
            return True
        
        return False
    
    sol([], 0, 0)

solution(nums, k)