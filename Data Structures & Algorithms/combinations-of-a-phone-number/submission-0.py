class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        dic={"2":["a","b","c"],"3":["d","e","f"],"4":["g","h","i"],"5":["j","k","l"],"6":["m","n","o"],"7":["p","q","r","s"],"8":["t","u","v"],"9":["w","x","y","z"]}

        res=[]
        path=[]
        lists=[]

        if len(digits)<1:
            return []

        def dfs(idx):
            if len(path)==len(digits):
                res.append("".join(path[:]))
                return
            
            val=dic[digits[idx]]

            for i in val:
                path.append(i)
                dfs(idx+1)
                path.pop()
        
        dfs(0)
        return res


            
            