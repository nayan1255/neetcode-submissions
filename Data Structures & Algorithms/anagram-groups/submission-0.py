class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grp_anagrams = {}
        for val in strs:
            sort_word = "".join(sorted(val))
            if sort_word in grp_anagrams:
                grp_anagrams[sort_word].append(val)
            else:
                grp_anagrams[sort_word] = [val]
        strs[:] = []
        strs.extend(grp_anagrams.values())
        return strs