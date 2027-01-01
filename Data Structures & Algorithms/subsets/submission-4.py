class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = []
        path = []
        n = len(nums) 
        
        def backtrack(i):
            results.append(path[:])
            
            for i in range(i, n):
                path.append(nums[i])
                backtrack(i+1)
                path.pop()
        
        backtrack(0)
        return results


