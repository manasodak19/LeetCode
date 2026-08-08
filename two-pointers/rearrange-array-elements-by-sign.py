class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        
        n=len(nums)
        result = [0] * n
        positiveindex,negativeindex=0,1

        for i in  range(0,n):
            if nums[i]>=0:
                result[positiveindex]=nums[i]
                positiveindex +=2
            else:
                result[negativeindex]=nums[i]
                negativeindex +=2
        return result       

