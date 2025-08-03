# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        mid = head
        temp = head
        count = 1
        while temp:
            if count % 2 == 0:
                mid = mid.next
            temp = temp.next
            count += 1
        return mid
