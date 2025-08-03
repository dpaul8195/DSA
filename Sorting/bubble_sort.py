class Solution:
    def bubbleSort(self, arr):
        # code here
        swap = False
        for i in range(len(arr) - 1):
            for j in range(len(arr) - i - 1):

                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swap = True

            if swap == False:
                return
