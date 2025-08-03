nums = [1, 2, 3]


def power_set(nums):
    def create(curr, s, n):
        if s == n:
            result.append(curr.copy())
            return
        
        curr.append(nums[s])
        create(curr, s + 1, n)
        curr.pop()
        create(curr, s + 1, n)
    result = []
    create([], 0, len(nums))
    print(result)

power_set(nums)