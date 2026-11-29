from heapq import heappush, heappop
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        res = []
        check = []
        for point in points:
            distance = (point[0] ** 2 + point[1] ** 2) ** 1/2
            heappush(check, (distance, point))
        while len(res) < k:
            _, point = heappop(check)
            res.append(point)
        return res