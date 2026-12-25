class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []
        candidates.sort()

        def dfs(i, total):
            
            if target == total:
                result.append(subset.copy())
                return
            if i >= len(candidates) or total + candidates[i] > target:
                return

            # 1. Pick candidates[i]
            subset.append(candidates[i])
            dfs(i + 1, total + candidates[i])
            subset.pop()

            # 2. Don't pick candidates[i]: skip all identical values
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            
            dfs(i + 1, total)

        dfs(0, 0)
        return result