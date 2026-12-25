from heapq import heappop_max, heappush_max
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Store the largest k elements in a heap, 
        heap = []

        for num in nums:
            heappush_max(heap, num)

        for _ in range(k - 1):
            heappop_max(heap)
        return heap[0]