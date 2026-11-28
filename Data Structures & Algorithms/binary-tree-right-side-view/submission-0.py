# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        temp=[]
        res=[]
        def dfs(node,depth):
            if node is None:
                return None
            
            if len(temp)==depth:
                temp.append([])
            
            if len(temp[depth])==0:
                temp[depth].append(node.val)
                res.append(node.val)
            dfs(node.right,depth+1)
            dfs(node.left,depth+1)
        
        dfs(root,0)
        return res
