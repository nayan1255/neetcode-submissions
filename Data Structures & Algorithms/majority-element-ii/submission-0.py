from collections import Counter
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        val = Counter(nums)
        n = len(nums) // 3
        nums[:] = []
        for index, value in val.items():
            if n < value:
                nums.append(index)
        return nums