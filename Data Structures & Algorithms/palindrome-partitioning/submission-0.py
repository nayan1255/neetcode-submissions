class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result, subset = [], []

        def dfs(i: int):
            if i == len(s):
                result.append(subset.copy())
                return
            for j in range(i, len(s)):
                sub = s[i : j + 1]
                if sub == sub[::-1]:
                    subset.append(sub)
                    dfs(j + 1)
                    subset.pop()

        dfs(0)
        return result
