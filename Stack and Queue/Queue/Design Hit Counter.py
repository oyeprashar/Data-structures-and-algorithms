from collections import deque


class HitCounter:

    def __init__(self):
        self.queue = deque([])
        self.ttl = 300

    def hit(self, timestamp):
        self.queue.append(timestamp)

    def evict(self, currentTimestamp):

        while self.queue:

            # more than 300s passed? Thats way too old to count
            if currentTimestamp - self.queue[0] >= self.ttl:
                self.queue.popleft()
            else:
                break

    def getHits(self, timestamp):

        # we need to remove all the requests which are more than 5 mins old based on this supplied timestamp

        self.evict(timestamp)
        return len(self.queue)

# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)