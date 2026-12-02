class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []

        def dfs(curr: list[int], index: int) -> None:
            if sum(curr) == target:
                res.append(curr.copy())
                return
            if index >= len(candidates) or sum(curr) > target:
                return
            
            curr.append(candidates[index])
            dfs(curr, index)
            curr.pop()
            dfs(curr, index + 1)
        dfs([], 0)
        return res
        