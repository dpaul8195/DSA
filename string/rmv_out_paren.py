s = "(()())(())"

result = str()
open = 0
for i in s:
    if i == "(" and open == 0:
        open += 1
        continue

    if i == ")" and open == 1:
        open -= 1
        continue

    if i == "(":
        open += 1

    if i == ")":
        open -= 1

    result = result + i

print(result)
