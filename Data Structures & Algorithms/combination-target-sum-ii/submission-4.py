class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res=[]
        path=[]
        candidates.sort()
        n=len(candidates)
        def dfs(start:int,currSum:int):
            if currSum==target:
                res.append(path[:])
                return
            
            for i in range(start,n):
                if i>start and candidates[i]==candidates[i-1]:
                    continue

                item=candidates[i]
                if currSum+item>target:
                    break
                
                path.append(item)
                dfs(i+1,currSum+item)
                path.pop()
            
        dfs(0,0)
        return res
                

            
