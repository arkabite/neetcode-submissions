class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        test=set()
        n=len(nums)
        res=[[]]
        def dfs(i,li):
            if i>=n:
                return
            
            li.append(nums[i])
            test.add(tuple(li))

            dfs(i+1,li)
            li.pop()
            dfs(i+1,li)
        
        for i in range(n):
            dfs(i,[])
        
        for i in test:
            res.append(list(i))

        return res