from collections import defaultdict
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        hash_map = defaultdict(int)

        def backtrack(index, curr_sum):
            if index == n:
                return 1 if curr_sum == target else 0
            state = (curr_sum, index)
            if state in hash_map:
                return hash_map[state]
            hash_map[state] = backtrack(index + 1, curr_sum + nums[index]) + backtrack(index + 1, curr_sum - nums[index])
            
            return hash_map[state]
            
        return backtrack(0, 0)