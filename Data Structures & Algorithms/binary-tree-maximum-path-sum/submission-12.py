# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res=float("-inf")

        def dfs(node):
            if not node:
                return 0

            rootVal=node.val
            left=max(dfs(node.left),0)
            right=max(dfs(node.right),0)

            val1=rootVal+left+right
            val2=rootVal+max(left,right)
            self.res=max(self.res,val1,val2)
            return val2
        
        dfs(root)
        return self.res