class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # res = []
        # left , right = 0 , k - 1

        # while right<len(nums):
        #     res.append(max(nums[left:right+1]))
        #     right += 1
        #     left += 1
        
        # return res

        # using max heaps

        q = collections.deque()
        res = []
        left = 0

        for right in range(len(nums)):
            while q and nums[q[-1]] < nums[right]:
                q.pop()
            
            q.append(right)

            if right >= k-1:
                # means we have a full window
                if q[0]< left:
                    q.popleft()
                res.append(nums[q[0]]) #this is the max in the queue
                left += 1
            
            # we want to check for out of bounds indices
        
        return res



