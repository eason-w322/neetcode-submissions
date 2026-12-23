# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def found(node, p, q):
            if not node:
                return 0
            left_found = found(node.left, p, q)
            right_found = found(node.right, p, q)
            if left_found  and right_found:
                return 2
            if left_found == 1 and (node.val == p.val or node.val == q.val):
                return 2
            if right_found == 1 and (node.val == p.val or node.val == q.val):
                return 2
            if node.val == p.val or node.val == q.val:
                return 1
            if right_found or left_found:
                return 1
            return 0
        
        if not root:
            return False
        if found(root, p, q) == 2:
            return root
        return self.lowestCommonAncestor(root.left, p, q) or self.lowestCommonAncestor(root.right, p, q)
        
            
            

        
            