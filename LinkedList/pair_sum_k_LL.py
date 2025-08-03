class Node:
    def __init__(self, data=0, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev


# Don't change the code above.


def findPairs(head: Node, k: int):

    # Write your code here.
    # Return boolean true or false.
    temp = head
    while temp.next:
        temp = temp.next
    tail = temp
    temp = head
    res = list()
    while temp and tail and temp.data <= tail.data:
        total = temp.data + tail.data
        if total == k:
            res.append([temp.data, tail.data])
            temp = temp.next
            tail = tail.prev
        elif total > k:
            tail = tail.prev
        else:
            temp = temp.next

    if not res:
        return []

    return res

x = Node(1)
y = Node(10)
x.next = y
y.prev = x

print(findPairs(x, 2))