# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         l = list()
#         temp = head
#         while temp:
#             l.append(temp.val)
#             temp = temp.next

#         l = sorted(l, reverse=True)
#         temp = head
#         while temp:
#             temp.val = l.pop()
#             temp = temp.next

#         return head


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        def middle(head):
            slow = head
            fast = head.next
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next

            return slow

        def merge(head1, head2):
            if head1.val < head2.val:
                head = head1
                l = head1.next
                r = head2
            else:
                head = head2
                l = head1
                r = head2.next

            temp = head
            while l and r:
                if l.val < r.val:
                    temp.next = l
                    l = l.next

                else:
                    temp.next = r
                    r = r.next

                temp = temp.next

            while l:
                temp.next = l
                l = l.next
                temp = temp.next

            while r:
                temp.next = r
                r = r.next
                temp = temp.next

            return head

        def mergesort(head):
            if not head.next:
                return head
            mid = middle(head)
            r_head = mid.next
            mid.next = None
            head1 = mergesort(head)
            head2 = mergesort(r_head)
            head = merge(head1, head2)
            return head

        return mergesort(head)
