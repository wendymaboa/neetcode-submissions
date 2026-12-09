class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows , cols = len(grid) , len(grid[0])
        visited = set()
        q=collections.deque()


        def bfs():

            while q:

                r,c = q.popleft()
                directions = [(1,0),(-1,0),(0,1),(0,-1)]

                for dr,dc in directions:
                    if r+dr in range(rows) and c+dc in range(cols) and (r+dr,c+dc) not in visited and grid[r+dr][c+dc] != -1 and grid[r+dr][c+dc] != 0 :
                        grid[r+dr][c+dc] = grid[r][c] + 1
                        visited.add((r+dr,c+dc))
                        q.append((r+dr,c+dc))


        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i,j)) # this is a tuple
                    visited.add((i,j))
        
        bfs()



                    
