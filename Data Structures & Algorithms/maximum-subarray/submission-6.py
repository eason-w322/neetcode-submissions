class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        global_max = float("-inf")
        n = len(nums)
        local_max = float("-inf")
        for i in range(n):
            local_max = max(local_max + nums[i], nums[i])
            if local_max > global_max:
                global_max = local_max
        return global_max

            



            
        