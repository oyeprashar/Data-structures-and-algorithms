"""
Logic to find the first node in cycle in LL:
    - fast and slow pointer will give us a node in the loop, this is where fast and slow meets
    - then we put a pointer at head named curr
    - increment curr and nodeInLoop until they are same
    - this is the first node in the loop

This works because how fast and slow covers distance by a factor of 2 and 1 (2:1 ratio)
"""


class Solution:

    def detectCycle(self, head):
        fast = head
        slow = head

        while fast.next is not None and fast.next.next is not None and slow is not None:
            fast = fast.next.next
            slow = slow.next

            if fast == slow:
                return fast

        return None

    def cycleStart(self, head):

        if head is None:
            return None

        nodeInLoop = self.detectCycle(head)

        if nodeInLoop is None:
            return -1

        curr = head
        while curr != nodeInLoop:
            curr = curr.next
            nodeInLoop = nodeInLoop.next

        return curr.data

