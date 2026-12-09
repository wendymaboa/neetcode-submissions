from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # using hashmaps? i am still not comfortable using them
        # The idea would be to store every number in the hashmap as a key of the value then increase the value 
        # if there's any key with the value 2 return true

        duplicate=defaultdict(int)

        for i in nums:
            duplicate[i] += 1
            if duplicate[i] == 2:
                return True
        
        return False

        