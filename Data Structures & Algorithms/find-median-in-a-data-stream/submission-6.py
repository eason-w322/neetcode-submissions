class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []

    def addNum(self, num: int) -> None:
        if self.minHeap and num >= self.minHeap[0]:
            heapq.heappush(self.minHeap, num)
        elif self.maxHeap and num < self.minHeap[0]:
            val = -num
            heapq.heappush(self.maxHeap, val)
        else:
            heapq.heappush(self.minHeap, num)
        if len(self.minHeap) > len(self.maxHeap) + 1:
            val = heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, -val)
        if len(self.maxHeap) > len(self.minHeap):
            val = heapq.heappop(self.maxHeap)
            val = -val
            heapq.heappush(self.minHeap, val)


    def findMedian(self) -> float:
        if len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        if self.minHeap and not self.maxHeap:
            return self.minHeap[0]
        elif self.maxHeap and not self.minHeap:
            return self.maxHeap[0]
        return (self.minHeap[0] - self.maxHeap[0])/2
        