l1 = [1, 3, 5]
l2 = [2, 4, 6, 8]


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def addLL(head, ele):
    new = Node(ele)
    temp = head
    while temp.next:
        temp = temp.next
    temp.next = new
    return head


def printLL(head):
    temp = head
    while temp:
        print(temp.data, end=" ")
        temp = temp.next

    print()
    return head


head1 = Node(l1[0])
for i in range(1, len(l1)):
    addLL(head1, l1[i])

head2 = Node(l2[0])
for i in range(1, len(l2)):
    addLL(head2, l2[i])


def merge(head1, head2):
    if head1.data < head2.data:
        head = head1
        l = head1.next
        r = head2
    else:
        head = head2
        l = head1
        r = head2.next

    temp = head
    while(l and r):
        if l.data < r.data:
            temp.next = l
            l = l.next

        else:
            temp.next = r
            r = r.next

        temp = temp.next

    while(l):
        temp.next = l
        l = l.next
        temp = temp.next

    while(r):
        temp.next = r
        r = r.next
        temp = temp.next
    
    return head

printLL(head1)
printLL(head2)
head = merge(head1, head2)
printLL(head)