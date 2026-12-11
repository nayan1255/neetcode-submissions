class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        for x in range(n):
            for y in range(x+1, n):
                if nums[x] + nums[y] == target:
                    return [x, y]

        # value = {}
        # for index, val in enumerate(nums):
        #     diff = target - val
        #     if diff in value:
        #         return [value[diff], index]
        #     value[val] = index

