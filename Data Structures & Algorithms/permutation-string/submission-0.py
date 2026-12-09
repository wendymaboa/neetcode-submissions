class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # keep frequencies , if they match then return true
        s1_freq = {}
        s2_freq = {}
        
        left , right = 0, len(s1)-1

        for i in s1:
            s1_freq[i] = 1 + s1_freq.get(i,0)

        while right<len(s2):
            for i in s2[left:right+1]:
                # have to fix the right + 1 if it's out of range
                s2_freq[i]= 1 + s2_freq.get(i, 0)
            
            if s2_freq != s1_freq:
                left += 1
                right += 1
                s2_freq.clear()
            else:
                return True
        
        return False
