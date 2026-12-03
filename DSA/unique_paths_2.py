class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        # Start ya end block hai toh 0 return karo
        if not obstacleGrid or obstacleGrid[0][0] == 1 or obstacleGrid[-1][-1] == 1:
            return 0
            
        cols = len(obstacleGrid[0])
        dp = [0] * cols
        dp[0] = 1  # Start cell init
        
        for row in obstacleGrid:
            for c in range(cols):
                if row[c] == 1:
                    dp[c] = 0  # Obstacle mila toh paths 0
                elif c > 0:
                    dp[c] += dp[c - 1]  # Left cell ke paths add karo
                    
        return dp[-1]  # Final destination paths

1d dp approach   - only 1 row arr use instead 2d grid
 tc- O(m*n) hr cell visit once       sc- O(n) n coln count
