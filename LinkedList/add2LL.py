# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def addTwoNumbers(
#         self, l1: Optional[ListNode], l2: Optional[ListNode]
#     ) -> Optional[ListNode]:
#         temp1 = l1
#         temp2 = l2
#         temp = l1

#         while temp1 and temp2:
#             temp1.val = temp1.val + temp2.val
#             if temp1.val / 10 >= 1:
#                 temp1.val = temp1.val % 10
#                 if not temp1.next:
#                     new = ListNode(1)
#                     temp1.next = new
#                 else:
#                     temp1.next.val += 1
#             temp = temp1
#             temp1 = temp1.next
#             temp2 = temp2.next

#         while temp1:
#             if temp1.val / 10 >= 1:
#                 temp1.val = temp1.val % 10
#                 if not temp1.next:
#                     new = ListNode(1)
#                     temp1.next = new
#                 else:
#                     temp1.next.val += 1
#             temp1 = temp1.next
#         if temp2:
#             temp.next = temp2

#         return l1


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        t1 = l1
        t2 = l2
        dummy = ListNode(-1)
        curr = dummy
        carry = 0
        while t1 or t2:
            data = 0
            if t1:
                data += t1.val
            if t2:
                data += t2.val

            data += carry
            carry = data // 10

            new = ListNode(data % 10)
            curr.next = new
            curr = curr.next

            if t1:
                t1 = t1.next
            if t2:
                t2 = t2.next
        if carry:
            new = ListNode(carry)
            curr.next = new

        return dummy.next
