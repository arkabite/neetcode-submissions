class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        path=[]
        val=["(",")"]
        def dfs(op,cl):
            if len(path)==(2*n):
                path_str="".join(path)
                if self.isValid(path_str):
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
            




    def isValid(self,val):
        check={")":"("}
        stack=[]
        for i in val:
            if i in check:
                if stack and check[i]==stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        
        return not stack