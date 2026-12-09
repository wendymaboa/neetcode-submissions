class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res += str(len(s))+"#"+s
        return res

    def decode(self, s: str) -> List[str]:
        # 5#hello5#world

        res = []
        i=0

        while i<len(s):
            # two pointers ?
            j = i
            while s[j] != "#" :
                j += 1
            length = int(s[i:j])
            # now j is at #
            res.append(s[j+1:j+1+length])
            i = j + 1 + length
        
        return res


            
