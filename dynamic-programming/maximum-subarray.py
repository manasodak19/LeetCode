class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
         #here negative numbers adding will lead to lower the maximum so what we do is set the total back to zero when negative total triggers

        maxi = float("-inf")
        total = 0

        for i in range(len(nums)):
            total += nums[i]
            maxi = max(maxi, total)

            if total < 0:
                total = 0

        return maxi