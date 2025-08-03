def combinationSum(candidates: list[int], target: int) -> list[list[int]]:
    def sol(curr, s, total):
        if total == target:
            result.append(curr.copy())
            return
        if total > target or s == len(candidates):
            return

        curr.append(candidates[s])
        total += candidates[s]
        sol(curr, s, total)
        curr.pop()
        total -= candidates[s]
        sol(curr, s + 1, total)

    result = []
    sol([], 0, 0)
    return result


print(combinationSum([1, 2, 3], 5))
