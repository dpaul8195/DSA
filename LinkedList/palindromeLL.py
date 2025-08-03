# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def isPalindrome(self, head: Optional[ListNode]) -> bool:
#         if not head:
#             return False

#         def palindrome(l):
#             s = 0
#             e = len(l) - 1
#             while s <= e:
#                 if l[s] != l[e]:
#                     return False
#                 s += 1
#                 e -= 1

#             return True

#         l = list()
#         temp = head
#         while temp:
#             l.append(temp.val)
#             temp = temp.next

#         return palindrome(l)


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# class Solution:
#     def isPalindrome(self, head: Optional[ListNode]) -> bool:
#         if not head:
#             return False

#         def sol(start, end):
#             if not end.next:
#                 return start
#             end = end.next
#             start = sol(start, end)
#             if start == False:
#                 return False
#             if start.val != end.val:
#                 return False
#             else:
#                 return start.next

#         start = head
#         end = head
#         res = sol(start, end)
#         if res == False:
#             return False
#         else:
#             return True


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        if not head.next:
            return True

        def reverse(head):
            curr = head
            back = head
            front = head.next
            head.next = None
            while front:
                back = curr
                curr = front
                front = front.next
                curr.next = back
            return curr

        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        new_head = reverse(slow.next)

        l = head
        r = new_head

        while r:
            if l.val != r.val:
                return False
            r = r.next
            l = l.next
        return True
