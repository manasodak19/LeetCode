from typing import List

class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        i = len(nums) - 1

        # Step 1: Find the pivot
        while i > 0 and nums[i - 1] >= nums[i]:
            i -= 1

        # Step 2: If no pivot exists, reverse the entire array
        if i < 1:
            nums[:] = nums[::-1]
        else:
            # Step 3: Find the successor
            j = len(nums) - 1
            while nums[j] <= nums[i - 1]:
                j -= 1

            # Step 4: Swap pivot and successor
            nums[j], nums[i - 1] = nums[i - 1], nums[j]

            # Step 5: Reverse the suffix
            left = i
            right = len(nums) - 1

            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1