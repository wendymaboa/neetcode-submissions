class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid), len(grid[0])
        visited = set()
        q = collections.deque()
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        minutes= 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i,j,0))
                    visited.add((i,j))
        
        while q:
            r,c,minute = q.popleft()

            added = False

            for dr,dc in directions:
                if dr+r in range(rows) and dc+c in range(cols) and (dr+r,dc+c) not in visited and grid[dr+r][dc+c] != 0:
                    grid[dr+r][dc+c] = 2
                    added = True
                    visited.add((dr+r,dc+c))
                    q.append((dr+r,dc+c,minute + 1))
                    minutes = max(minutes, minute + 1)


        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return -1

        return minutes 
