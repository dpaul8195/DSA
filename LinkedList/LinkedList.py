class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def insertLL(self, data):
        new = Node(data)
        temp = self
        while(temp.next):
            temp = temp.next

        temp.next = new
        return self

    def printLL(self):
        temp = self
        while(temp):
            print(temp.data, end = ' ')
            temp = temp.next
        print()

    def search(self, ele):
        temp = self
        while(temp):
            if temp.data == ele:
                return True
            temp = temp.next
        return False

    def deleteNode(self, ele):
        temp = self
        temp2 = None
        while(temp):
            if temp.data == ele:
                if temp == self:
                    self = self.next
                else:
                    temp2.next = temp.next

                return ele
            temp2 = temp
            temp = temp.next

        return None

    def length(self):
        count = 0
        temp = self
        while(temp):
            temp = temp.next
            count += 1

        return count


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7]
    head = Node(arr[0])
    for i in range(1, len(arr)):
        head.insertLL(arr[i])
    
    head.printLL()
    head.deleteNode(4)
    head.printLL()