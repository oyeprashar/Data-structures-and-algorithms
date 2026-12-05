"""
** Cloudflare **
You are given two integer arrays capacity and used, both of length n. Partition i can hold capacity[i] units of
data and currently stores used[i] units.

Data can be moved between partitions freely, in chunks of any size. Return the minimum number of partitions
needed to store all of the data currently spread across the partitions.

Put another way, find the size of the smallest subset of partitions whose total capacity is at least the
 total amount of data stored across all partitions.


Approach : Greedy and very simple
    - Add up all the amount stored
    - Sort the disk in descending order
    - do totaData - current disk capacity
    - When totalData becomes <= 0, we have an answer

"""

def findMinPartition(capacity, used):

    totalData = sum(used)
    capacity.sort(reverse = True)
    totalDiskUsed = 0

    for i in range(len(capacity)):

        if totalData <= 0:
            break

        totalData -= capacity[i]
        totalDiskUsed += 1

    return totalDiskUsed


print(findMinPartition(capacity = [10, 20, 30, 40], used = [5, 10, 15, 20]))
print(findMinPartition(capacity = [5, 5, 5], used = [3, 3, 3]))
print(findMinPartition(capacity = [3, 8], used = [0, 0]))
