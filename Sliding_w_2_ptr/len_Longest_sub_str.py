class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        j = 0
        n = len(s)
        seen = ""
        maxi = 0
        while i < n and j < n:
            if s[j] not in seen:
                seen += s[j]
                j += 1
            else:
                maxi = max(len(seen), maxi)
                seen = seen[1:]
                i += 1

        maxi = max(len(seen), maxi)
        return maxi
