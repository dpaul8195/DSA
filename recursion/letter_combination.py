from typing import List
def letterCombinations(digits: str) -> List[str]:
    if not digits:
        return []

    d = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz",
    }

    def backtrack(curr, idx):
        if idx == len(digits):
            result.append(curr)
            return

        letters = d[digits[idx]]
        for i in letters:
            backtrack(curr + i, idx + 1)

    result = []
    backtrack("", 0)
    return result

print(letterCombinations('23'))