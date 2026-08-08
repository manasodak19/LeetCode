class Solution:
    def findMissingAndRepeatedValues(self, grid):
        
        seen = set()
        repeated = 0
        actual_sum = 0

        for row in grid:
            for num in row:
                
                actual_sum += num

                if num in seen:
                    repeated = num
                else:
                    seen.add(num)

        n = len(grid)
        expected_sum = (n * n) * (n * n + 1) // 2

        missing = expected_sum + repeated - actual_sum

        return [repeated, missing]