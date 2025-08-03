class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


def reverseDLL(head):
    # Write your code here
    temp = head.next
    head.prev = head.next
    head.next = None
    if not temp:
        return head
    while temp.next:
        temp2 = temp.next
        temp.next = temp.prev
        temp.prev = temp2
        temp = temp2
    head = temp
    head.next = head.prev
    head.prev = None
    return head
