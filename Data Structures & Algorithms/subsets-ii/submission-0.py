class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []
        nums.sort()  # 1. Sort to group duplicates together

        def dfs(i):
            if i >= len(nums):
                result.append(subset.copy())
                return

            # Decision 1: Include nums[i]
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()

            # Decision 2: Exclude nums[i] (backtrack)
            
            # 2. Skip all duplicates of nums[i]
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            
            dfs(i + 1)

        dfs(0)
        return result
