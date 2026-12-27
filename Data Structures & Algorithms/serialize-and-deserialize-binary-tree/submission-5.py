# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        results = []
        def dfs_preorder(node):
            if not node:
                results.append("#")
                return
            results.append(str(node.val))
            dfs_preorder(node.left)
            dfs_preorder(node.right)
        
        dfs_preorder(root)
        return ",".join(results)


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        index = 0
        n = len(data)
        def dfs(i):
            nonlocal index
            if index >= n:
                return
            if data[i] == "#":
                index += 1
                return None
            root = TreeNode(val = int(data[i]))
            index += 1
            root.left = dfs(index)
            root.right = dfs(index)
            return root
        return dfs(0)
        

        
