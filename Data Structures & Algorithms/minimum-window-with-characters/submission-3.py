class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if t == "": return ""

        t_map , s_map = {},{}
        left = 0
        resLen , res = float("inf") , [-1,-1]

        for i in t:
            t_map[i] = 1 + t_map.get(i, 0)
        
        need , have = len(t_map), 0

        for right in range(len(s)):

            if s[right] in t_map:
                s_map[s[right]] = 1 + s_map.get(s[right],0)
                if s_map[s[right]] == t_map[s[right]]: # we've met a requirement
                    have += 1
            
            while have == need:
                if right-left+1 < resLen:
                    resLen = right - left + 1
                    res = [left,right]
                if s[left] in s_map:
                    s_map[s[left]] -= 1
                    if s_map[s[left]] < t_map[s[left]]:
                        have -= 1
                left += 1
        
        l , r = res

        return s[l:r+1] if resLen != float("inf") else ""


        

        
                
                

