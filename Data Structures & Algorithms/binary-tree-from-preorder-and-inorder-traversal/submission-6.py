# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_index = {val: idx for idx, val in enumerate(inorder)}
        preorder_index = {val: idx for idx, val in enumerate(preorder)}
        def dfs(left, right, root_index):
            if left > right:
                return
            value = preorder[root_index]
            root = TreeNode(val = value)
            mid = inorder_index[value]

            root.left = dfs(left, mid - 1, root_index + 1)
            root.right = dfs(mid + 1, right, root_index + (mid - left) + 1)
            return root
        return dfs(0, len(inorder) - 1, 0)