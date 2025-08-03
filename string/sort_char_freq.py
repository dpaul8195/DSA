s = "2a554442f544asfasssffffasss"

n = len(s)

freq = 122 * [0]
for i in range(n):
    freq[ord(s[i]) - ord("0")] += 1

l = []

for i in range(len(freq)):
    if freq[i] != 0:
        l.append((freq[i], i))

m = len(l)

for i in range(m):
    for j in range(i + 1, m):
        if l[i][0] < l[j][0]:
            l[i], l[j] = l[j], l[i]

result = ""
for i in range(m):
    for j in range(l[i][0]):
        result += chr(l[i][1] + ord("0"))

print(result)
