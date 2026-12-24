class Solution:
    def orangesRotting(self, grid: List[List[str]]) -> int:
        m=len(grid)
        n=len(grid[0])
        direction={
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        }
        fresh=0
        count=0
        queue=collections.deque()

        # 统计各种橘子数量
        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    queue.append((i,j))
                    grid[i][j]=0
                if grid[i][j]==1:
                    fresh+=1
        
        # 模拟橘子腐烂过程
        while queue:
            unfresh=len(queue)
            uf_flag=False
            
            for _ in range(unfresh):
                x,y=queue.popleft()
                for dx,dy in direction:
                    nx=x+dx
                    ny=y+dy

                    if 0<=nx<m and 0<=ny<n and grid[nx][ny]==1:
                        grid[nx][ny]=0
                        queue.append((nx,ny))
                        fresh-=1
                        uf_flag=True
            # 完成一轮腐烂
            if  uf_flag:
                count+=1
            
        # 腐烂完成
        if not fresh:
            return count
        else:
            return -1
