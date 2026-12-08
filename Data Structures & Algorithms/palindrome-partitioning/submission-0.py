class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res=[]
        path=[]
        n=len(s)
        def dfs(start):
            if start==n:
                res.append(path[:])
                return
            

            for j in range(start,n):
                sub=s[start:j+1]
                if sub==sub[::-1]:
                    path.append(sub)
                    dfs(j+1)
                    path.pop()

        
        dfs(0)
        return res

