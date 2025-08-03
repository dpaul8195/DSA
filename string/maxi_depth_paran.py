s = "()(())((()()))"

n = len(s)
count = 0
maxi = 0

for i in range(n):
    if(s[i] == "("):
        count += 1
    if(s[i] == ")"):
        maxi = max(count, maxi)
        count -= 1

print(maxi)
