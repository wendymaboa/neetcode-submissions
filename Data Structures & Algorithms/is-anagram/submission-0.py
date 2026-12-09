class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        Smap= {}
        Tmap= {}

        for letter in s:
            if letter not in Smap :
                Smap[letter] = 1
            else:
                Smap[letter] += 1
        
        for letter in t:
            if letter not in Tmap :
                Tmap[letter] = 1
            else:
                Tmap[letter] += 1
        
        if Smap == Tmap:
            return True
        
        return False
        
        