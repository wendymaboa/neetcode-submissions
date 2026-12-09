class Solution:

    def encode(self, strs: List[str]) -> str:

        # encode the string to eg hello to 5#hello
        # length of the string and a delimeter

        res=''

        for i in strs:
            res += str(len(i))+'#'+ i
        
        return res



    def decode(self, s: str) -> List[str]:

        # read in the length and then if the next element if a delimeter, convert that to a number
        # then take the length and count from the last element then repeat the process
        # 5#hello2#hi
        res,i=[],0

        while i<len(s):
            j=i
            while s[j]!='#':
                j += 1
            length=int(s[i:j])
            word = s[j+1:j+1+length]
            res.append(word)
            i=j+1+length
        
        return res


