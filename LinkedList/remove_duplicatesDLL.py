class Node:
    def __init__(self, data=0, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev


# Don't change the code above.


def removeDuplicates(head: Node) -> Node:
    # Write your code here
    while head.next and head.data == head.next.data:
        head = head.next

    head.prev = None
    temp = head
    while temp:
        while temp.next and temp.data == temp.next.data:
            temp.prev.next = temp.next
            temp.next.prev = temp.prev
            temp = temp.next

        temp = temp.next

    return head
