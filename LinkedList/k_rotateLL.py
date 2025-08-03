# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# # self.val = val
# #         self.next = next
# class Solution:
#     def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
#         if not k or not head:
#             return head

#         def reverse(head, num):
#             if not head:
#                 return None, None
#             prev = head
#             curr = head
#             front = head.next
#             head.next = None
#             num -= 1
#             while num and front:
#                 curr = front
#                 front = front.next
#                 curr.next = prev
#                 prev = curr
#                 num -= 1
#             head = prev
#             return head, front

#         def length(head):
#             temp = head
#             count = 0
#             while temp:
#                 temp = temp.next
#                 count += 1

#             return count

#         len1 = length(head)
#         k = k % len1
#         head1, next_head = reverse(head, len1 - k)
#         head2, _ = reverse(next_head, k)
#         head.next = head2
#         head, _ = reverse(head1, len1)
#         return head


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not k or not head:
            return head
        temp = head
        len1 = 1
        while temp.next:
            temp = temp.next
            len1 += 1
        tail = temp
        tail.next = head
        k = k % len1
        temp = head
        count = len1 - k - 1
        while temp and count:
            temp = temp.next
            count -= 1
        head = temp.next
        temp.next = None
        return head
