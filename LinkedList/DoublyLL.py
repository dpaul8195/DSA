arr = [1, 2, 3, 4, 5]

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def insert(head, ele):
    temp = head
    new = Node(ele)
    while(temp.next):
        temp = temp.next
    temp.next = new
    new.prev = temp

def printDLL(head):
    temp = head
    while(temp):
        print(temp.data, end = " ")
        temp = temp.next
    print()

def delete(head, ele):
    temp = head
    if temp.data == ele:
        head = temp.next
        temp.next.prev = None
        return head
    temp = temp.next
    while(temp):
        if temp.data == ele:
            temp.prev.next = temp.next
            temp.next.prev = temp.prev
            return head
        temp = temp.next

def insert_at(head, idx, ele):
    temp = head
    new = Node(ele)
    if idx == 0:
        head.prev = new
        new.next = head
        head = new
        return head
    count = 1
    while temp.next:
        if count == idx:
            new.prev = temp
            new.next = temp.next
            temp.next = new
            return head
        temp = temp.next
        count += 1

    if count == idx:
        new.prev = temp
        new.next = temp.next
        temp.next = new
        return head

if __name__ == "__main__":
    head = Node(1)
    arr = [2, 3, 4, 5, 6]
    for i in range(len(arr)):
        insert(head, arr[i])

    printDLL(head)
    delete(head, 2)
    printDLL(head)
    head = delete(head, 1)
    printDLL(head)
    head = insert_at(head, 2, 10)
    printDLL(head)
