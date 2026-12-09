class Solution:
    def isPalindrome(self, s: str) -> bool:
        left , right = 0,len(s)-1

        while left<=right :
            if not self.isAlpha(s[left]):
                left += 1
                continue
            if not self.isAlpha(s[right]):
                right -= 1
                continue
            
            if self.isAlpha(s[left]) and self.isAlpha(s[right]):
                if s[left].lower() == s[right].lower():
                    left += 1
                    right -= 1
                else:
                    return False
        
        return True
    
    def isAlpha(self, c):
        return (ord('A')<= ord(c) <= ord('Z') or ord('a')<=ord(c)<=ord('z') or ord('0')<= ord(c) <= ord('9'))
