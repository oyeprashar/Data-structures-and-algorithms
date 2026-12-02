
"""
How to avoid duplicates?
    - The problem statements want us to not return duplicate quadruplet (by value and not index)
    - so 1 2 1 2 is same as 2 1 2 1
    - So make the above to cases 1 1 2 2 we sort the array and then use a set to eliminate the duplicates

Time complexity : O(nlogn) + O(n^3)
"""






class Solution:
    def fourSum(self, nums, target):

        nums.sort()
        ans = set()

        for i in range(len(nums) - 3):
            for j in range(i + 1, len(nums) - 2):

                left = j + 1
                right = len(nums) - 1

                while left < right:

                    currSum = nums[i] + nums[j] + nums[left] + nums[right]

                    if currSum == target:
                        ans.add((nums[i], nums[j], nums[left], nums[right]))
                        left += 1
                        right -= 1

                    elif currSum > target:
                        right -= 1

                    else:
                        left += 1

        return list(ans)


