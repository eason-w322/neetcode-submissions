import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.data = sorted(nums, reverse = True)
        self.k = k
        self.queue = []
        #heapq.heapify(self.queue)
        i = 0 
        while i < k and i < len(self.data):
            heapq.heappush(self.queue, self.data[i])
            i += 1


    def add(self, val: int) -> int:
        heapq.heappush(self.queue, val)
        if len(self.queue) > self.k:
            val = heapq.heappop(self.queue)
            #self.deque.appendleft(val)
        return self.queue[0]
        


