class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # # check if we dont have edges but we have more than 1 nodes
        # if not edges and n not in range(2):
        #     return False
        # visited =  set()
        # # q = collections.deque()
        # # q.append(edges[0])
        # myMap = {i:[] for i in range(n)}

        # for i,j in edges:
        #     myMap[i].append(j)

        # # 1. extra edges check
        # if len(edges)>= n:
        #     return False
        
        # res = []
        
        # # 2 cycle detection (i could use dfs) or (fast slow pointer) mmh
        # # while q:
        # #     first , second = q.popleft()

        # def dfs(i):
        #     if i in visited:
        #         return False
            
        #     if myMap[i] == []:
        #         if i not in res:
        #             res.append(i)
        #         return True
            
        #     visited.add(i)
        #     for nxt in myMap[i]:
        #         if not dfs(nxt): return False
            
        #     visited.remove(i)
        #     myMap[i] = []
        #     res.append(i)

        #     return True
        
        # for i in range(n):
        #     if not dfs(i): return False
        
        # # 3. Check for disconnected nodes ? how ?
        # if len(res) != n:
        #     return False

        # return True


        myMap = {i:[] for i in range(n)}
        visited = set()

        for i,j in edges:
            myMap[i].append(j)
            myMap[j].append(i)
        
        # detect a cycle

        def dfs(i,prev):
            if i in visited:
                return False
            
            visited.add(i)
            for j in myMap[i]:
                if j == prev:
                    continue
                if not dfs(j, i):
                    return False
            
            return True
        
        # for i in range(n):
        #     if not dfs(myMap[i], -1)

        return dfs(0,-1) and n == len(visited)




        
