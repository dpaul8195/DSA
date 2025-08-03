class MinStack:

    def __init__(self):
        self.arr = []
        self.t = 0
        self.mini = float("inf")

    def push(self, val: int) -> None:
        self.mini = min(self.mini, val)
        self.arr.append([val, self.mini])
        self.t += 1

    def pop(self) -> None:
        self.t -= 1
        val = self.arr.pop()
        if self.t == 0:
            self.mini = float("inf")
            return
        self.mini = self.arr[-1][1]

    def top(self) -> int:
        self.t -= 1
        val = self.arr[self.t][0]
        self.t += 1
        return val

    def getMin(self) -> int:
        self.t -= 1
        val = self.arr[self.t][1]
        self.t += 1
        return val


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
