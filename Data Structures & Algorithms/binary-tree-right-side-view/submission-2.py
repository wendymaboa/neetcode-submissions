# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        # if not root.right:
        #     return [root.val]
        
        # lowkey i can use bfs taking advantage of how it works

        res=[]
        q=collections.deque()
        q.append(root)

        while q:
            qLen=len(q)
            keep=[]

            for i in range(qLen):
                node=q.popleft()
                keep.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(keep[-1])
        
        return res
