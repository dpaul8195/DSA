a = [3, 4, 5, 2]

largest = a[0]
sec_largest = -1
smallest = a[0]
sec_smallest = -1
for i in a:
    if i < largest and i > sec_largest:
        sec_largest = i
    if i > largest:
        sec_largest = largest
        largest = i
    if i > smallest and i < sec_smallest:
        sec_smallest = i
    if i < smallest:
        sec_smallest = smallest
        smallest = i
    
    l = [sec_largest, sec_smallest]

print(l)