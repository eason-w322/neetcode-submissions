class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        dp_max = [0] * n
        dp_min = [0] * n

        dp_min[0] = nums[0]
        dp_max[0] = nums[0]

        for i in range(1, n):
            c1 = dp_max[i-1] * nums[i]
            c2 = dp_min[i-1] * nums[i]
            c3 = nums[i]

            max_val = max(c1, c2, c3)
            min_val = min(c1, c2, c3)
            dp_max[i] = max_val
            dp_min[i] = min_val
        
        return max(dp_max)



