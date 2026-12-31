class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n1, n2 = len(s1), len(s2)
        n3 = len(s3)
        if n1 + n2 != n3:
            return False
        hash_map = {}

        def backtrack(i, j):
            if i + j >= n3:
                return True
            state = (i, j)
            if state in hash_map:
                return hash_map[state]
        
            if i < n1 and s3[i + j] == s1[i] and backtrack(i + 1, j):
                hash_map[state] = True
            elif j < n2 and s3[i + j] == s2[j] and backtrack(i, j + 1):
                hash_map[state] = True
            else:
                hash_map[state] = False

            return hash_map[state]

        return backtrack(0, 0)
    