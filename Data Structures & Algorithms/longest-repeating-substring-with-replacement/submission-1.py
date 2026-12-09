class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        charCount = {}

        # A:2 , B:3
        # A A A~ B A B B*


        left = 0 # 1
        maxLength = 0

        for right in range(len(s)):
            charCount[s[right]] = 1 + charCount.get(s[right],0)
            
            if right-left+1 - max(charCount.values()) <= k:
                maxLength = max(maxLength,right-left+1) # 2 , 3 , 4 , 5
            else:
                
                charCount[s[left]] -= 1
                left += 1
                # its like after this i dont check the new string i just move on.
        
        return maxLength


                
