from heapq import heappop, heappush
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Store the largest k elements in a heap, 
        heap = []

        for num in nums:
            heappush(heap, -num)

        for _ in range(k - 1):
            heappop(heap)

        return -heap[0]