class Solution:
    
    def singleNumber(self, nums: List[int]) -> int:

        ans = 0

        # Check all 32 bits
        for i in range(32):

            count = 0

            # Count set bits at ith position
            for num in nums:

                if (num >> i) & 1:
                    count += 1

            # If count is not multiple of 3
            if count % 3 != 0:
                ans = ans | (1 << i)

        # Handle negative numbers
        if ans >= 2**31:
            ans -= 2**32

        return ans