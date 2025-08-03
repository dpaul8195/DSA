class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class Stack:
    # Write your code here
    def __init__(self):
        # Write your code here
        self.head = None
        self.top = None

    def getSize(self):
        # Write your code here
        temp = self.head
        count = 0
        while temp:
            count += 1
            temp = temp.next
        return count

    def isEmpty(self):
        # Write your code here
        return self.head == None

    def push(self, data):
        # Write your code here
        new = Node(data)
        if isEmpty():
            self.head = new
            self.top = new
            return
        self.top.next = new
        self.top = new

    def pop(self):
        # Write your code here
        temp = head
        while temp.next and temp.next != self.top:
            temp = temp.next

        self.top = temp
        return

    def getTop(self):
        # Write your code here
        return top.data
