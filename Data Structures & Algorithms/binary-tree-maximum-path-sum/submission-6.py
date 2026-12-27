# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxSum = float("-inf")
        def dfs(node):
            nonlocal maxSum
            if not node:
                return 
            left_max = dfs(node.left)
            right_max = dfs(node.right)
            if not left_max and not right_max:
                maxSum = max(maxSum, node.val)
                return node.val
            if left_max and not right_max:
                maxSum = max(maxSum, node.val, node.val + left_max)
                return max(node.val, node.val + left_max)    
            if not left_max and right_max:
                maxSum = max(maxSum, node.val, node.val + right_max)
                return max(node.val, node.val + right_max)
            if left_max and right_max:
                maxSum = max(maxSum, node.val, left_max + right_max + node.val, left_max + node.val, right_max + node.val)
                return max(node.val, left_max + node.val, right_max + node.val)
        dfs(root)
        return maxSum
            
            

