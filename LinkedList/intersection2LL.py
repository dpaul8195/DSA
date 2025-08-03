# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, x):
# #         self.val = x
# #         self.next = None


# class Solution:
#     def getIntersectionNode(
#         self, headA: ListNode, headB: ListNode
#     ) -> Optional[ListNode]:
#         d = dict()
#         temp = headA
#         while temp:
#             d[temp] = 1
#             temp = temp.next

#         temp = headB
#         while temp:
#             if temp in d:
#                 return temp

#             temp = temp.next

#         return None


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


class Solution:
    def getIntersectionNode(
        self, headA: ListNode, headB: ListNode
    ) -> Optional[ListNode]:
        len1 = 0
        temp = headA
        while temp:
            len1 += 1
            temp = temp.next

        len2 = 0
        temp = headB
        while temp:
            len2 += 1
            temp = temp.next

        temp1 = headA
        temp2 = headB
        if len1 > len2:
            for _ in range(len1 - len2):
                temp1 = temp1.next
        else:
            for _ in range(len2 - len1):
                temp2 = temp2.next

        while temp1 and temp2:
            if temp1 == temp2:
                return temp1
            temp1 = temp1.next
            temp2 = temp2.next

        return None
