"""

Problem statement :
    1. Simulate fixed size array
    2. In normal queue, elements are shifted once something is popped out, but this is a "circular" queue where we can
        go to the start if there is an empty space there

    Logic :
        1. We save the index of the first valid element in the queue
        2. first valid index + current size = new insertion index
        3. first valid is only moved when we remove this first valid element using dequeue
        4.  % self.maxSize is done so that we dont run out of bounds and we go to the start of the queue
        5. full and empty checks are done before these operations so we dont try invalid indices

"""


class MyCircularQueue:

    def __init__(self, k):
        self.queue = [None] * k
        self.frontIndex = 0
        self.maxSize = k
        self.currentSize = 0

    def enQueue(self, value):

        # ran out of capacity
        if self.isFull():
            return False

        insertionIndex =self.frontIndex
        # initialisation
        if self.currentSize > 0:
            insertionIndex = (self.frontIndex + self.currentSize) % self.maxSize

        self.queue[insertionIndex] = value
        self.currentSize += 1
        return True


    def deQueue(self):

        if self.isEmpty():
            return False


        self.frontIndex = (self.frontIndex + 1) % self.maxSize
        self.currentSize -= 1

        return True

    def Front(self):

        if self.isEmpty():
            return -1

        return self.queue[self.frontIndex]

    def Rear(self):

        if self.isEmpty():
            return -1

        rearIndex = (self.frontIndex + self.currentSize - 1) % self.maxSize
        return self.queue[rearIndex]

    def isEmpty(self):

        return self.currentSize == 0

    def isFull(self):
        return self.currentSize == self.maxSize