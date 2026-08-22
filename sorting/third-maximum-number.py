def thirdMax(nums: List[int]) -> int:
    # Use float('-inf') as sentinel (outside 32-bit integer range)
    first = second = third = float('-inf')

    for num in nums:
        # Skip duplicates
        if num == first or num == second or num == third:
            continue
        if num > first:
            # New largest: shift everything down
            third = second
            second = first
            first = num
        elif num > second:
            # New second largest: shift third down
            third = second
            second = num
        elif num > third:
            # New third largest
            third = num

    # If third was never assigned, return the maximum
    return third if third != float('-inf') else first