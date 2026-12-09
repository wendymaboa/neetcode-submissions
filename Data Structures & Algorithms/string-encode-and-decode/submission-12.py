class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs==[]:
            return " "
        return '#£'.join(strs)

    def decode(self, s: str) -> List[str]:
        if s==" ":
            str=[ ]
            return str

        return s.split('#£')
