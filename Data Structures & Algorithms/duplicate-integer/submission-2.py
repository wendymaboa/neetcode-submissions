class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupli = set()

        for i in nums:
            if i not in dupli:
                dupli.add(i)
            else:
                return True
        
        return False
        