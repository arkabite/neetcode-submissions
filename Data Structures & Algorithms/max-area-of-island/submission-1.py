class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.res=0
        rows,cols=len(grid),len(grid[0])
        seen=set()

        def dfs(r,c,temp):
            if r<0 or c<0 or r>=rows or c>=cols or (r,c) in seen or grid[r][c]==0:
                return 
            
            seen.add((r,c))
            temp.add((r,c))
            self.res=max(self.res,len(temp))
            dfs(r+1,c,temp)
            dfs(r-1,c,temp)
            dfs(r,c+1,temp)
            dfs(r,c-1,temp)
        
        
        for r in range(rows):
            for c in range(cols):
                if (r,c) not in seen and grid[r][c]==1:
                    dfs(r,c,set())
        
        return self.res

