class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count=0
        numset=set(nums) 
        # used a hashset cuz it takes o(1) to lookup something instead of o(n) with a normal array

        for a in numset:
            if a-1 not in numset:
                length = 1
                while a+1 in numset:
                    length += 1
                    a += 1
                count = max(count,length)
            continue
        
        return count
        