class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        complements ={}

        for i in range(len(nums)):
            comp = target - nums[i]
            
            if comp in complements:
                # return [] i want to return the indices
                return [complements[comp],i]
            complements[nums[i]] = i