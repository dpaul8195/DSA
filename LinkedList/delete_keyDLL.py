class Node:
    def __init__(self, data=0, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev


# Don't change the code above.


def deleteAllOccurrences(head: Node, k: int) -> Node:
    # Write your code here
    temp = head
    while head and head.data == k:
        head = head.next

    if not head:
        return head

    head.prev = None
    temp = head.next
    while temp:
        if temp.data == k:
            temp.prev.next = temp.next
            if temp.next:
                temp.next.prev = temp.prev

        temp = temp.next

    return head
