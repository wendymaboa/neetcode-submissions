class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numSet = set(nums)
        maxCount = 0
        
        # i = 0

        # while i<len(numSet):
        #     count = 1
        #     nxt = numSet[i]+1
        #     while nxt in numSet or numSet[i]-1 in numSet:
        #         count += 1
        #         i += 1
        #     maxCount = max(maxCount,count)

        # if i-1 is not in the set it means i is the start of the sequence

        for i in numSet:
            if i-1 in numSet:
                # means i is not the start of a set
                continue
            else:
                # i is the start of a new set
                count = 0
                curr = i
                while curr in numSet:
                    count += 1
                    curr += 1
                
                maxCount = max(maxCount,count)
        
        return maxCount
                    
