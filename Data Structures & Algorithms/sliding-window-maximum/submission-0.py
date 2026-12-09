class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        left , right = 0 , k - 1

        while right<len(nums):
            res.append(max(nums[left:right+1]))
            right += 1
            left += 1
        
        return res