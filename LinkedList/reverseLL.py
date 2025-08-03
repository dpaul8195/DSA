# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        temp = head.next
        temp3 = head.next
        temp2 = head
        head.next = None
        while temp3:
            temp3 = temp3.next
            temp.next = temp2
            temp2 = temp
            temp = temp3
        return temp2
