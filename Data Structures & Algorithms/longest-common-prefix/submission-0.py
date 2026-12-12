class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort()
        res = ""
        for i, letter in enumerate(strs[0]):
            for word in strs[1:]:
                if word[i] != letter:
                    return res
            res += letter
        return res