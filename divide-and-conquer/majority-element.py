class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        ans = None
        freq = 0

        for num in nums:
            if freq == 0:
                ans = num

            if ans == num:
                freq += 1
            else:
                freq -= 1

        return ans



