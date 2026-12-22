# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        global_max = 0
        def height(node):
            nonlocal global_max
            if not node:
                return 0
            if not node.left and not node.right:
                return 0
            
            left_edge = 0
            right_edge = 0
            left_height = height(node.left)
            if node.left:
                left_edge = 1
            right_height = height(node.right)
            if node.right:
                right_edge = 1
            if left_height + right_height + left_edge + right_edge > global_max:
                global_max = left_height + right_height + left_edge + right_edge
            return 1 + max(left_height, right_height)
        
        height(root)
        return global_max


        
            
            