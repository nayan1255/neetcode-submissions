class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        
        memo = {0:1}

        def dfs(remaining: int) -> int:
            if remaining < 0:
                return 0
            if remaining in memo:
                return memo[remaining]

            total = 0
            for num in nums:
                total += dfs(remaining - num)

            memo[remaining] = total
            return total

        return dfs(target)