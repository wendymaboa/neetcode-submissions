class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count=0
        numset=set(nums)

        for a in numset:
            if a-1 not in numset:
                length = 1
                while a+1 in numset:
                    length += 1
                    a += 1
                count = max(count,length)
            continue
        
        return count
        