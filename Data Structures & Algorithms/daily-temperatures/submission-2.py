class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = []

        for i in range(len(temperatures)):
            left,right = i,i+1
            while right<len(temperatures) and left<right:
                if temperatures[right]>temperatures[left]:
                    dist = right - left
                    res.append(dist)
                    break
                else:
                    right += 1
            
            if right == len(temperatures):
                res.append(0)
            
            
        return res