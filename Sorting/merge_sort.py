class Solution:

    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(nums1, nums2):
            i = 0
            j = 0
            n1 = len(nums1)
            n2 = len(nums2)
            res = list()
            while i < n1 and j < n2:
                if nums1[i] < nums2[j]:
                    res.append(nums1[i])
                    i += 1
                else:
                    res.append(nums2[j])
                    j += 1

            while i < n1:
                res.append(nums1[i])
                i += 1

            while j < n2:
                res.append(nums2[j])
                j += 1

            return res

        def merge_sort(nums, s, e):
            if e - s == 1:
                return nums[s : s + 1]
            m = s + (e - s) // 2
            nums1 = merge_sort(nums, s, m)
            nums2 = merge_sort(nums, m, e)
            return merge(nums1, nums2)

        return merge_sort(nums, 0, len(nums))
