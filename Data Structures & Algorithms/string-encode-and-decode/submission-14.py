class Solution:

    def encode(self, strs: List[str]) -> str:
        # append the each string with it's length number and a delimeter
        # then combine the list as a string

        encoded_list = []

        for i in strs:
            length = len(i)
            encoded = str(length) + "#" + i
            encoded_list.append(encoded)
        
        output= "".join(encoded_list)

        return output

    def decode(self, s: str) -> List[str]:

        # we have e.g 5#hello4#teen ...
        # get a string need a way to read in the string
        res,i=[],0

        while i<len(s):
            j=i
            while s[j] != "#":
                j=j+1
            length= int(s[i:j])
            res.append(s[j+1:j+1+length])
            i=j+1+length
        
        return res
                
