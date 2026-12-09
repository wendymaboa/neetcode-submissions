# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # mmh

        
        if not p and not q:
            return True
        if not p or not q:
            return False
        
        stack=[p,q]
        while stack:
            q_node,p_node=stack.pop(),stack.pop()

            if q_node.val != p_node.val:
                return False

            if p_node.left and q_node.left:
                if p_node.left.val == q_node.left.val:
                    stack.append(p_node.left)
                    stack.append(q_node.left)
                else:
                    return False
            elif p_node.left or q_node.left:
                return False
            
            if p_node.right and q_node.right:
                if p_node.right.val == q_node.right.val:
                    stack.append(p_node.right)
                    stack.append(q_node.right)
                else:
                    return False
            elif p_node.right or q_node.right:
                return False
        
        return True
