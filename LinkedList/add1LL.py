class Node:
    def __init__(self, data=0, next=None):
        self.data = data
        self.next = next


# Don't change the code above.


def addOne(head: Node) -> Node:
    # write your code here
    def sol(node):
        if not node:
            return 1

        r = sol(node.next)
        node.data = node.data + r
        if node.data == 10:
            node.data = 0
            return 1
        else:
            return 0

    r = sol(head)
    if r == 1:
        new = Node(1)
        new.next = head
        head = new

    return head
