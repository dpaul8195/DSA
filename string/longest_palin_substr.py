s = "bba"

n = len(s)

result = ""

# odd length
for i in range(n):
    l, r = i, i
    while l >= 0 and r < n and s[l] == s[r]:
        l -= 1
        r += 1
    if len(s[l + 1: r]) > len(result):
        result = s[l + 1: r]

    # even length
for i in range(n - 1):
    l, r = i, i + 1
    while l >= 0 and r < n and s[l] == s[r]:
        l -= 1
        r += 1
    if len(s[l + 1 : r]) > len(result):
        result = s[l + 1 : r]

print(result)
