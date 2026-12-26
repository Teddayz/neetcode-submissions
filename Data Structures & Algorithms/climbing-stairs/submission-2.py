class Solution:
    def __init__(self):
        self.hash_map = {0: 0, 1: 1, 2: 2}
        
    def climbStairs(self, n: int) -> int:
        if n not in self.hash_map:
            self.hash_map[n] = self.climbStairs(n - 1) + self.climbStairs(n - 2)
        return self.hash_map[n]