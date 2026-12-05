class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        path=[]
        n=len(nums)
        def dfs(i,val):
            if val==target:
                res.append(path[:])
                return
            
            if val>target or i>=n:
                return
            
            path.append(nums[i])
            dfs(i,val+nums[i])
            path.pop()
            dfs(i+1,val)
        
        dfs(0,0)
        
        return res