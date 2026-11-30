"""
return the len of the Longest increasing subsequence (LIS)
"""


class Solution:

    def binarySearch(self, left, right, arr, targetValue, ansIndex):

        if left > right:
            return -1

        mid = (left + right) // 2

        if arr[mid] >= targetValue:
            ansIndex[0] = mid
            return self.binarySearch(left, mid - 1, arr, targetValue, ansIndex)

        else:
            return self.binarySearch(mid + 1, right, arr, targetValue, ansIndex)


    def lis(self, arr):

        sequence = [arr[0]]

        for i in range(1, len(arr)):

            if arr[i] > sequence[-1]:
                sequence.append(arr[i])

            else:
                # find the smallest element in the sequence that is greater than current element and replace it
                ansIndex = [None]
                self.binarySearch(0, len(sequence) - 1, sequence, arr[i], ansIndex)

                if ansIndex[0] is not None:
                    sequence[ansIndex[0]] = arr[i]

        return len(sequence)

