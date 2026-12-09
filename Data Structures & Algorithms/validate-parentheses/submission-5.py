class Solution:
    def isValid(self, s: str) -> bool:
        myMap = {']':'[' , '}':'{' , ')':'('}
        stack = []

        for i in s:
            if i == '{' or i == '(' or i=='[':
                stack.append(i)
            else:
                # meaning i is a closing bracket
                if not stack or stack[-1] != myMap[i]:
                    return False
                stack.pop()
        
        if not stack:
            return True
        else:
            return False
                    