class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        minval = val
        if len(self.stack) != 0:
            minval = min(val,self.stack[-1][-1])
        self.stack.append(tuple([val,minval]))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][-1]
