lass Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
         if not grid:
            return 0  

        rows = len(grid)  
        cols = len(grid[0]) 
        island_count = 0

        def sink_island(r, c):   
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":  
                return

            grid[r][c] = "0"  # phle khud ko 0 kiya taki no infin loop then other direc

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]: #python way of 4 direction 
                sink_island(r + dr, c + dc)

        for r in range(rows):  
                for c in range(cols):
                    if grid[r][c] == "1": #jb bhi kisi rc pe 1 mila usi se upr explore bhejna 
                        island_count += 1
                        sink_island(r, c) #dfs yha se andr jata h 0 banata h charo direct ko

        return island_count


            

        
