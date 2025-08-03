# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
#         def delete(head, idx):
#             if not head.next:
#                 return
#             if idx == 0:
#                 head = head.next
#                 return head
#             temp = head
#             count = 0
#             prev = head
#             while temp:
#                 if count == idx:
#                     prev.next = temp.next

#                 prev = temp
#                 temp = temp.next
#                 count += 1
#             return head

#         temp = head
#         length = 0
#         while temp:
#             length += 1
#             temp = temp.next
#         print(length)
#         return delete(head, length - n)


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            return
        slow = head
        fast = head
        for _ in range(n):
            fast = fast.next

        if not fast:
            head = head.next
            return head
        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return head
