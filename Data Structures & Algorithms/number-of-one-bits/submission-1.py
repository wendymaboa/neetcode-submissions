class Solution:
    def hammingWeight(self, n: int) -> int:
        num = str(bin(n)[2:])
        res = 0

        for i in range(len(num)-1,-1,-1):
            if num[i] == "1":
                res += 1
        
        return res