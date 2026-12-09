class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # have 2 pointers, let l stay at position 0
        # move the right pointer, if the right pointer is less than the left pointer
        # update the left pointer to point at the right pointer
        # move the right pointer
        # but if the right pointer is bigger than the left pointer
        # calculate the difference, and update to the max.
        # return the max difference

        left = 0
        right = 1
        difference = 0

        # while or for loop ?

        while right < len(prices):
            # looking for a price to buy
            if prices[right]<prices[left]:
                left=right
            # if the prices[right]=prices[left] move right, if prices[right]>prices[left] cal
            elif prices[right]>prices[left]:
                profit= prices[right]-prices[left]
                difference=max(difference,profit)
            right += 1
        return difference
            

        