class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        n=len(nums)
        def dfs(i,path,seen):
            if len(path)==n:
                res.append(path[:])
                return
            
            for j in range(n):
                if nums[j] not in seen:
                    path.append(nums[j])
                    seen.add(nums[j])
                    dfs(j,path,seen)
                    path.pop()
                    seen.remove(nums[j])

        dfs(0,[],set())

        return res