class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # res = []

        # for i in range(len(temperatures)):
        #     left,right = i,i+1
        #     while right<len(temperatures) and left<right:
        #         if temperatures[right]>temperatures[left]:
        #             dist = right - left
        #             res.append(dist)
        #             break
        #         else:
        #             right += 1
            
        #     if right == len(temperatures):
        #         res.append(0)
            
            
        # return res

        # using a stack

        res = [0] * len(temperatures)
        stack = []

        for i,temp in enumerate(temperatures):
            while stack and stack[-1][0]<temp:
                res[stack[-1][1]] = i - stack[-1][1]
                stack.pop()
            stack.append((temp,i))
        
        return res