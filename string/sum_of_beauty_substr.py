s = "aabcbaa"

res = 0
for i in range(len(s)):
    freq = dict()
    for j in range(i, len(s)):
        freq[s[j]] = freq.get(s[j], 0) + 1
        maxi = float('-inf')
        mini = float('inf')
        for f in freq:
            maxi = max(maxi, freq[f])
            mini = min(mini, freq[f])
        res += maxi - mini

print(res)
