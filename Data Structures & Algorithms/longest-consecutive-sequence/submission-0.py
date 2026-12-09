class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count=0

        for a in nums:
            if a-1 not in nums:
                length = 1
                while a+1 in nums:
                    length += 1
                    a += 1
                count = max(count,length)
            continue
        
        return count
        