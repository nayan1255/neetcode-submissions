class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for val in range(1, len(nums)):
            if nums[val] == nums[val-1]:
                return True
        return False