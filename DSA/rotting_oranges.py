from collections import deque

class Solution:  #Multi-Source Breadth-First Search (BFS) pattern
    def orangesRotting(self, grid):
        if not grid:
            return 0 

        rows = len(grid)
        cols = len(grid[0])
        queue = deque() #queue ds as bfs explores level by level(min by min) list gives 0n but queue give O(1) pop 
        fresh_count = 0 # count upfront to not count 2d grid at end 
        time = 0

        for r in range(rows): #scan grid to count fresh oranges
            for c in range(cols):
                if grid[r][c] == 2: #if orange rotten its coordinates r,c go into queue as its multisource bfs if 5 rotten oranges at min 0 
                    queue.append((r, c))  # so all 5 start in queue ek sth all spread their rot not one after other
                elif grid[r][c] == 1:
                    fresh_count += 1

        if fresh_count == 0:
                return 0 

        directions = [(-1,0), (1,0), (0, -1), (0,1)] #grid up down left right -1,0 is row -1 upr jana col -1 left

        while queue and fresh_count > 0:  #time loop jb tk queue me elements h aur fresh oranges
            time += 1  #har iteration of loop me ek min

            for _ in range(len(queue)):
                r, c = queue.popleft()  #poping sabse aage wala coordinte roten wale ke  to rot others 

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc # nr , nc are dr dc but new name for code flow 

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2  #change fresh or to rot 
                        fresh_count -= 1  #decrement counter 0 hote hi loop end and as fresh rotten ho rhe h so - 
                        queue.append((nr, nc))  #next rotten orange ko queue ke piche lagana 

        return time if fresh_count == 0 else -1 

# MULTI SOURCE BFS (graph traversal) , time - O(m*n) hr grid ke hr cell ko max ek ya do bar check, space - O(m*n) worst case me agr sare oranges rotten toh queue size grid ke brabr 
