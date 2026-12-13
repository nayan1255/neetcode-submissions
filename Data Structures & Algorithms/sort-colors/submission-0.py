class Solution:
    def sortColors(self, nums: List[int]) -> None:
        maxii = max(nums) + 1
        count = [0] * maxii

        for val in nums:
            count[val] += 1

        nums[:] = []
        for index, value in enumerate(count):
            nums.extend([index] * value)
        
        return nums