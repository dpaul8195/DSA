s = "badc"
t = "baba"

d = dict()

for i in range(len(s)):
    d[s[i]] = t[i]

flag = True
for i in range(len(s)):
    if d[s[i]] != t[i]:
        flag = False
        break

d.clear()

for i in range(len(s)):
    d[t[i]] = s[i]

for i in range(len(s)):
    if d[t[i]] != s[i]:
        flag = False
        break

print(flag)
