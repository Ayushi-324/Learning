class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []  # Final answer store karne ke liye

        def backtrack(start, path):
            # Base case: jab combination ki length k ho jaye
            if len(path) == k:
                res.append(path[:])  # Copy append karein, reference nahi
                return

            # Optimization (Pruning): sirf utne numbers loop karein jinse k elements poore ho sakein
            need = k - len(path)
            for i in range(start, n - need + 2):
                path.append(i)  # Number choose karein
                backtrack(i + 1, path)  # Next number ke liye aage badhein
                path.pop()  # Backtrack: last number hata kar naya try karein

        backtrack(1, [])
        return res
      
BACKTRACKING     tc- O(k*(n/k))     sc- O(k)
