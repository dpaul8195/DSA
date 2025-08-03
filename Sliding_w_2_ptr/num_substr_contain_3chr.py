class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        seen = [-1, -1, -1]
        count = 0
        for i in range(len(s)):
            seen[ord(s[i]) - ord("a")] = i
            count += min(seen) + 1

        return count
