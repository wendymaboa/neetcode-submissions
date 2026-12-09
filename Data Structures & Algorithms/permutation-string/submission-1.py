class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # keep frequencies , if they match then return true
        s1_freq = {}
        s2_freq = {}
        
        left , right = 0, len(s1)-1
        first_iteration = True

        for i in s1:
            s1_freq[i] = 1 + s1_freq.get(i,0)

        while right<len(s2):
            if first_iteration:
                for i in s2[left:right+1]:
                    # slicing is forgiving
                    s2_freq[i]= 1 + s2_freq.get(i, 0)
                first_iteration = False
            else:
                s2_freq[s2[left-1]] -= 1
                if s2_freq[s2[left-1]] == 0:
                    del s2_freq[s2[left-1]]
                
                s2_freq[s2[right]] = 1+s2_freq.get(s2[right],0)
            
            if s2_freq != s1_freq:
                left += 1
                right += 1
            else:
                return True
        
        return False
