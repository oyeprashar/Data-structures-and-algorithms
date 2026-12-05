"""
Approach :
    1. Select the highest profit first
    2. Schedule it as late as possible

The intuition is simple, it's like completing the HW at the very end, that way you save time to do important things
that you need to submit before it.
"""


class Solution:
    def jobSequencing(self, deadline, profit):

        jobs = []
        for i in range(len(deadline)):
            jobs.append([profit[i], deadline[i]])

        jobs.sort(reverse=True)
        schedule = [False] * (len(jobs) + 1)
        totalProfit = 0
        jobsCompleted = 0

        for profit, deadline in jobs:

            # step 1: find the slot

            spot = None
            while deadline > 0:
                if schedule[deadline] is False:
                    spot = deadline
                    break
                deadline -= 1

            # step 2 : block the spot and take the profit
            if spot is not None:
                totalProfit += profit
                schedule[deadline] = True
                jobsCompleted += 1


        return [jobsCompleted, totalProfit]

s = Solution()
print(s.jobSequencing(deadline= [4, 1, 1, 1], profit = [20, 10, 40, 30]))

