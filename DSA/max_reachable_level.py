class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        level = x
        time_left = t

        while level < 100:
            if level < 70:
                needed = fastRate
            else:
                needed = slowRate

            if time_left < needed: #stop agr time nhi bacha for next level 
                break

            time_left -= needed
            level += 1

        return level 
        
