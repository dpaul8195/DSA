arr = [5, 1, 2, 3, 4]

# def solution(arr):
#     s = 0
#     e = len(arr) - 1
#     mini = float('inf')
#     idx = -1

#     while(s <= e):
#         m = s + (e - s) // 2

#         if(arr[m] < mini):
#             mini = arr[m]
#             idx = m
#         if(arr[s] >= mini and arr[e] >= mini):
#             s += 1
#             e -= 1
#         elif(arr[s] <= mini <= arr[e]):
#             e = m - 1
#         else:
#             s = m + 1

#     return idx


def findKRotation(self, arr):
    s = 0
    e = len(arr) - 1
    n = len(arr)

    while s < e:
        mid = s + (e - s) // 2

        # If mid element is less than end, minimum is in left half
        if arr[mid] < arr[e]:
            e = mid
        elif arr[mid] > arr[e]:
            s = mid + 1
        else:  # When duplicates make it hard to decide
            e -= 1

    return s  # or return arr[s] for the minimum value


# print(solution(arr))
