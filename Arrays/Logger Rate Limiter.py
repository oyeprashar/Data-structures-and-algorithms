class Logger:

    def __init__(self):
        self.messages = dict()

    def shouldPrintMessage(self, timestamp, message):


        if message in self.message and timestamp - self.messages[message] >= 10:
            return False

        self.messages[message] = timestamp
        return True



# Your Logger object will be instantiated and called as such:
# obj = Logger()
# param_1 = obj.shouldPrintMessage(timestamp,message)