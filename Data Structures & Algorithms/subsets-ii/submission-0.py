class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res=[]
        seen=set()
        path=[]
        n=len(nums)
        nums.sort()
        check=set()
        def dfs(i):
            if i>=n:
                if tuple(path) not in check:
                    res.append(path[:])
                    check.add(tuple(path))
                return

            if i not in seen:
                seen.add(i)
                path.append(nums[i])
            
            dfs(i+1)
            seen.remove(i)
            path.pop()
            dfs(i+1)
        
        dfs(0)

        return res
