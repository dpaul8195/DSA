# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# class Solution:
#     def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

#         def sol(head):
#             if not head or not head.next:
#                 return head

#             new_head = sol(head.next)
#             front = head.next
#             front.next = head
#             head.next = None
#             return new_head

#         return sol(head)


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        def sol(front, prev):
            if not front:
                return prev

            res = sol(front.next, front)
            front.next = prev
            prev.next = None
            return res

        return sol(head.next, head)
