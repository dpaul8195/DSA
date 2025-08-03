class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        n = len(s)
        freq = [0] * 26
        max_len = 0
        max_freq = 0
        while r < n:
            freq[ord(s[r]) - ord("A")] += 1
            max_freq = max(max_freq, freq[ord(s[r]) - ord("A")])
            change = r - l + 1 - max_freq
            if change <= k:
                max_len = max(r - l + 1, max_len)

            else:
                while change > k:
                    freq[ord(s[l]) - ord("A")] -= 1
                    max_freq = max(freq)
                    l += 1
                    change = r - l + 1 - max_freq
            r += 1
        return max_len
