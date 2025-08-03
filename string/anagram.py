s = "rat"
t = "car"

# Better
# if(len(s) != len(t)):
#     print(False)

# s_sort = sorted(s)
# t_sort = sorted(t)

# if(s_sort == t_sort):
#     print(True)
# else:
#     print(False)


#optimal

freq = 26 * [0]

for i in s:
    freq[ord(i) - ord("a")] += 1

for i in t:
    freq[ord(i) - ord("a")] -= 1

for i in freq:
    if i != 0:
        print(False)

print(True)