from typing import List


class Solution:

  def letterCombinations(self, digits: str) -> List[str]:
    # Edge case: agar input khali hai toh empty list return karo
    if not digits:
      return []

    # Keypad mapping
    phone = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz",
    }
    res = []

    def backtrack(index: int, path: list):
      # Base case: saare digits process ho gaye, result mein add karo
      if index == len(digits):
        res.append("".join(path))
        return

      # Current digit ke har letter ke liye recursive call
      for char in phone[digits[index]]:
        path.append(char)  # Choose
        backtrack(index + 1, path)  # Explore
        path.pop()  # Backtrack (undo)

    backtrack(0, [])
    return res

Backtracking (DFS)        tc- O(n*4^n) hr digit ke max 4 letters (7&9) str join me O(n)          sc-O(n) recursion stack depth
