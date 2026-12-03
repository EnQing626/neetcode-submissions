class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m,n=len(grid),len(grid[0])
        dirs=[[0,1],[1,0],[-1,0],[0,-1]]
        used=[[False]*n for _ in range(m)]
        res=0
        def dfs(x,y):
            for dir in dirs:
                next_x=x+dir[0]
                next_y=y+dir[1]
                if next_x<0 or next_x>=m or next_y<0 or next_y>=n:
                    continue
                if used[next_x][next_y]==False and grid[next_x][next_y]=='1':
                    used[next_x][next_y]=True
                    dfs(next_x,next_y)

        for i in range(m):
            for j in range(n):
                if not used[i][j] and grid[i][j]=='1':
                    res+=1
                    used[i][j]=True
                    dfs(i,j)
        return res