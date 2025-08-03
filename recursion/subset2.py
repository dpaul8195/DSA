from typing import List
def subsetsWithDup(nums: List[int]) -> List[List[int]]:
    def sol(curr, s):
        for i in range(s, len(nums)):
            if i > s and nums[i] == nums[i - 1]:
                continue

            curr.append(nums[i])
            sol(curr, i + 1)
            curr.pop()

        result.append(curr.copy())

    result = []
    nums = sorted(nums)
    sol([], 0)
    return result

print(subsetsWithDup([1, 2, 1, 3]))