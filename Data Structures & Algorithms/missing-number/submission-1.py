class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        # for i in range(len(nums)+1):
        #     if i not in nums:
        #         return i

        res = len(nums)
        for i in range(len(nums)):
            res = res ^ i ^ nums[i]
        
        return res