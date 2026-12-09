class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # make a hashmap, then won't i need a double loop nope
        # i am stuck can i sort ? that's nlongn

        s_freq={}
        t_freq={}

        for i in s:
            if i not in s_freq:
                s_freq[i]=0
            s_freq[i] += 1
        
        for j in t:
            if j not in t_freq:
                t_freq[j]=0
            t_freq[j] += 1
        
        if s_freq == t_freq :
            return True
        return False
            