class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        queue = [-val for val in nums]
        heapq.heapify(queue)
        for _ in range(k-1):
            heapq.heappop(queue)
        return -queue[0]

