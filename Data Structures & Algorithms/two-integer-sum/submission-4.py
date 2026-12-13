class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # 1st attempt O(n^2)
        # for i,x in enumerate(nums):
        #     for j,y in enumerate(nums):
        #         if x + y == target and i != j:
        #             return [i,j] 
        
        numDict = {}

        for i,x in enumerate(nums):
            numDict[x] = i
        
        # numDict = {3:0, 4:1, 5:2, 6:3}

        for i,y in enumerate(nums):
            secondNum = target - y
            if secondNum in numDict and numDict.get(secondNum) != i :
                return [i,numDict.get(secondNum)]

        