class Solution:
    def rob(self, nums: List[int]) -> int:

        def rob_helper(nums):
            n = len(nums)
            if n == 0:
                return 0
            elif n == 1:
                return nums[0]
            dp = [0] * n
            dp[0] = nums[0]
            dp[1] = max(nums[0], nums[1])
            for i in range(2, n):
                dp[i] = max(dp[i-1], dp[i-2] + nums[i])
            
            return max(dp)
        
        n = len(nums)
        if n == 1:
            return nums[0]
        return max(rob_helper(nums[1:]), rob_helper(nums[:-1]))


