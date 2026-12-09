class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # we'll use kadane's algorithm
        maxSum=nums[0]
        currSum=0

        for i in nums:
            currSum=max(currSum,0) #we do this so we dont have a negative sum
            currSum += i
            maxSum = max(maxSum,currSum)
        
        return maxSum