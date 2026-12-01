class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        vis=[[False]*m for _ in range(n)]
        q=deque()
        ans=0
        for i in range(n):
            for j in range(m):
                if grid[i][j]==2:
                    q.append(((i,j),0))
        while q:
            (i,j),time=q.popleft()
            ans=max(ans,time)
            if i-1>=0 and not vis[i-1][j] and grid[i-1][j]==1:
                vis[i-1][j]=True
                q.append(((i-1,j),time+1))
            if j+1<m and not vis[i][j+1] and grid[i][j+1]==1:
                vis[i][j+1]=True
                q.append(((i,j+1),time+1))
            if i+1<n and not vis[i+1][j] and grid[i+1][j]==1:
                vis[i+1][j]=True
                q.append(((i+1,j),time+1))
            if j-1>=0 and not vis[i][j-1] and grid[i][j-1]==1:
                vis[i][j-1]=True
                q.append(((i,j-1),time+1))
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1 and not vis[i][j]:
                    return -1
        return ans