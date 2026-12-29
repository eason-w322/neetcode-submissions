class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        smaller = []
        equal = []
        larger = []
        pivot = nums[0]

        for num in nums:
            if num < pivot:
                smaller.append(num)
            elif num == pivot:
                equal.append(num)
            elif num > pivot:
                larger.append(num)
        
        if len(larger) >= k:
            return self.findKthLargest(larger, k)
        
        elif len(larger) + len(equal) >= k:
            return equal[0]
        
        else:
            return self.findKthLargest(smaller, k-len(larger)-len(equal))