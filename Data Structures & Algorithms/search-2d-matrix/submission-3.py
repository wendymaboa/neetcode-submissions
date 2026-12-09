class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows , cols = len(matrix) , len(matrix[0])
        # if a target is greater than the last element in the row
        # go down
        # if a target is smaller than the first element in the row
        # go up

        r = 0
        left , right = 0 , len(matrix[0]) - 1

        while r<rows:
            if target > matrix[r][cols-1]:
                r +=1
            else:
                # are we in the correct row lmao ???
                while left<= right:
                    middle = (right + left) // 2
                    if matrix[r][middle] < target:
                        left = middle + 1
                    elif matrix[r][middle] > target:
                        right = middle - 1
                    else:
                        return True
                return False
        
        return False

