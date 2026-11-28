# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res=[]

        def dfs(node,val):
            if node is None:
                return None

            if node.val>=val:
                res.append(node.val)
                val=node.val
            
            dfs(node.right,val)
            dfs(node.left,val)
        
        dfs(root,root.val)

        return len(res)
            

