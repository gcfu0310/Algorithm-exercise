from typing import List
import collections

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m=len(grid)
        n=len(grid[0])
        queue=collections.deque()
        count=0
        directions={
            (-1,0),
            (1,0),
            (0,-1),
            (0,1)
        }
        for i in range(m):
            for j in range(n):
                if grid[i][j]=='1':
                    count+=1
                    grid[i][j]='0'
                    queue.append((i,j))
                while queue:
                    x,y=queue.popleft()
                    for dx,dy in directions:
                        nx=x+dx
                        ny=y+dy
                        if 0<=nx<m and 0<=ny<n and grid[nx][ny]=="1":
                            grid[nx][ny]='0'
                            queue.append((nx,ny))
        return count