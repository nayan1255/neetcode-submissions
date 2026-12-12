from collections import Counter

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        val = len(nums) // 2
        counts = Counter(nums)
        
        for num, count in counts.items():
            if count > val:
                return num
