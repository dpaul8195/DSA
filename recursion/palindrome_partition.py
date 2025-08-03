from typing import List

def palindrome(s):
    i = 0
    j = len(s) - 1
    while i <= j:
        if s[i] != s[j]:
            return False
        i += 1
        j -= 1

    return True

def partition(s: str) -> List[List[str]]:
    def backtrack(curr, idx):
        if idx == len(s):
            result.append(curr.copy())
            return

        for i in range(idx, len(s)):
            if palindrome(s[idx : i + 1]):
                curr.append(s[idx : i + 1])
                backtrack(curr, i + 1)
                curr.pop()

    result = []
    backtrack([], 0)
    return result

print(partition("aab"))