class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.sort()
        value = 1  # Start looking from the smallest positive integer (1)
        
        for val in nums:
            if val == value:
                value += 1
            elif val > value:  # Only stop once we skip past `value`
                return value
                
        return value  # Handles cases where all numbers are <= 0 or consecutive up to the end
