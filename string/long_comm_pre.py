strs = ["ab", "a"]

result = strs[0]

for i in range(1, len(strs)):
    n = min(len(result), len(strs[i]))
    for j in range(n):
        if strs[i][j] != result[j]:
            result = result[:j]
            break

    result = result[:n]

print(result)
