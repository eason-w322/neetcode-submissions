class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        max_dp = [0] * n
        min_dp = [0] * n

        max_dp[0] = nums[0]
        min_dp[0] = nums[0]

        for i in range(1, n):
            c1 = nums[i]
            c2 = nums[i] * max_dp[i-1]
            c3 = nums[i] * min_dp[i-1]
            maximum = max(c1, c2, c3)
            minimum = min(c1, c2, c3)

            max_dp[i] = maximum
            min_dp[i] = minimum
        
        return max(max_dp)



