class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows=len(grid)
        columns=len(grid[0])
        grid_copy=deepcopy(grid)
        fresh_count=0
        q=deque()

        for r in range(rows):
            for c in range(columns):
                if grid_copy[r][c]==2:
                    q.append((r,c))
                elif grid_copy[r][c]==1:
                    fresh_count+=1

        minutes=0
        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        while q and fresh_count>0:
            minutes+=1
            for _ in range(len(q)):
                x,y=q.popleft()

                for dx,dy in directions:
                    nx=x+dx
                    ny=y+dy
                    if nx<0 or nx==rows or ny<0 or ny==columns:
                        continue
                    if grid_copy[nx][ny]==0 or grid_copy[nx][ny]==2:
                        continue
                    grid_copy[nx][ny]=2
                    fresh_count-=1
                    q.append((nx,ny))


        if fresh_count>0:
            return -1
        return minutes



                

        