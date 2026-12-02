class CustomStack:

    def __init__(self, maxSize):
        self.maxSize = maxSize
        self.stack = []
        self.currentSize = 0

    def push(self, x) -> None:

        if self.currentSize < self.maxSize:
            self.currentSize += 1
            self.stack.append(x)

    def pop(self):
        if len(self.stack) > 0:
            self.currentSize -= 1
            return self.stack.pop()

        return -1

    def increment(self, k, val):

        otherElements = 0

        if k < self.currentSize:
            otherElements = self.currentSize - k

        tempStack = []

        for _ in range(otherElements):
            tempStack.append(self.stack.pop())

        while self.stack:
            tempStack.append(self.stack.pop() + val)

        while tempStack:
            self.stack.append(tempStack.pop())
