class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        base_word = strs[0]
        if len(strs) == 0:
            return ""
        else:
            result = ""
            for i in range(len(base_word)):
                for word in strs[1:]:
                    if len(word) == i or base_word[i] != word[i]:
                        return result
                result += base_word[i]
        return result