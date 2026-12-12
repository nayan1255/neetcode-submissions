class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for index, value in enumerate(nums):
            if value != val:
                nums[k] = nums[index]
                k+=1
        return k