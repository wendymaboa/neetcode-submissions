class Solution:

    def encode(self, strs: List[str]) -> str:

        newWord = ""
        if not strs:
            return ""
        for word in strs:
            leng=len(word)
            newWord += str(leng) + ":"+ word
        
        return newWord

    def decode(self, s: str) -> List[str]:

        newStr=[]
        i=0

        if not s:
            return []

        while i<len(s):
            j=s.index(":",i) # i think this wants to find the first : after i

            wordLeng=int(s[i:j])

            newStr.append(s[j+1:j+1+wordLeng])

            i=j+1+wordLeng

        return newStr



        

