class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # complement 

        complement = {}

        for i,j in enumerate(nums):
            comps= target - j
            if comps in complement:
                return [complement[comps],i]
            
            complement[j] = i
            
