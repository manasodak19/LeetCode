
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)

        # Sum of numbers from 0 to n
        expected_sum = n * (n + 1) // 2

        # Sum of elements in the array
        actual_sum = 0
        for num in nums:
            actual_sum += num

        # Missing number
        return expected_sum - actual_sum