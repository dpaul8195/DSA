s = "abcde"
goal = "abced"

if(len(s) != len(goal)):
    print(False)

if goal in s + s:
    print(True)
else:
    print(False)
