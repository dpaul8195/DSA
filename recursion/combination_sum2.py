
def combinationSum2(candidates: list[int], target: int) -> list[list[int]]:
    def sol(curr, s, total):
        if total == target:
            result.append(curr.copy())
            return
        if total > target:
            return

        for i in range(s, len(candidates)):
            if i > s and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > target:
                break
            curr.append(candidates[i])
            sol(curr, i + 1, total + candidates[i])
            curr.pop()

    candidates = sorted(candidates)
    result = []
    sol([], 0, 0)
    return result

print(combinationSum2([1, 2, 1, 3], 3))