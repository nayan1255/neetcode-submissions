class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        value = {}
        for index, val in enumerate(nums):
            diff = target - val
            if diff in value:
                return [value[diff], index]
            value[val] = index