from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        
        # Go through the grid and add all rotten oranges into a queue
        # Then until the queue is empty, we add all the neighbours which are oranges and turn them into 
        # rotten oranges and add 1 to res
        res = 0
        frontier = deque()
        visited = set()
        m, n = len(grid), len(grid[0])
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    frontier.append((r, c, 0))
                    visited.add((r, c))
        DIRS = [(-1, 0), (0, -1), (0, 1), (1, 0)]
        while frontier:
            row, col, time = frontier.popleft()
            res = max(res, time)
            for dr, dc in DIRS:
                new_row, new_col = row + dr, col + dc
                if 0 <= new_row < m and 0 <= new_col < n and grid[new_row][new_col] == 1 and (new_row, new_col) not in visited:
                    grid[new_row][new_col] = 2
                    visited.add((new_row, new_col))
                    frontier.append((new_row, new_col, time + 1)) 
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    return -1
        return res