class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowMap = defaultdict(set)
        colMap = defaultdict(set)
        subMap = defaultdict(set)

        for i in range(9):
            for j in range(9):

                if board[i][j] == ".":
                    continue
                
                # checking for rows
                if board[i][j] in rowMap[i]:
                    return False
                rowMap[i].add(board[i][j])

                # checking for cols
                if board[i][j] in colMap[j]:
                    return False
                colMap[j].add(board[i][j])

                # checking for sub-boxes (tricky)
                if board[i][j] in subMap[(i // 3, j // 3)]:
                    return False
                subMap[(i//3,j//3)].add(board[i][j])
            
        
        return True

                