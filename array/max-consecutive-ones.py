class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        maximum = 0
        count = 0

        n = len(nums)

        for i in range(n):

            if nums[i] == 1:
                count += 1
#update only when count goes ahead of maximum 
                if count > maximum:
                    maximum = count

            else:
                count = 0

        return maximum