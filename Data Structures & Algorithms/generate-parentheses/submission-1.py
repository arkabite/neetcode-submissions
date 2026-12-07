class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        path=[]
        val=["(",")"]
        def dfs(op,cl):
            if len(path)==(2*n):
                path_str="".join(path)
                res.append(path_str)
                return
            
            if op<n:
                path.append("(")
                dfs(op+1,cl)
                path.pop()
                
            if cl<op:
                path.append(")")
                dfs(op,cl+1)
                path.pop()
        
        dfs(0,0)

        return res
            


