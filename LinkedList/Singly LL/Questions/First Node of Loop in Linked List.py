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

