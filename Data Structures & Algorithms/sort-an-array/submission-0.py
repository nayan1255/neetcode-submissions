class Solution:
    def merge(self, array, left, right):
        if left < right:
            mid = (left + right) // 2
            self.merge(array, left, mid)
            self.merge(array, mid + 1, right)
            self.divide_sort(array, left, right, mid)
        return array

    def divide_sort(self, array, left, right, mid):
        
        sizeleft = mid - left + 1
        sizeright = right - mid

        leftarray = [0] * sizeleft
        rightarray = [0] * sizeright

        for x in range(sizeleft):
            leftarray[x] = array[x+left]
        
        for y in range(sizeright):
            rightarray[y] = array[y+mid+1]
        
        pointer = left
        pointer1, pointer2 = 0, 0

        while pointer1 < sizeleft and pointer2 < sizeright:

            if leftarray[pointer1] <= rightarray[pointer2]:
                array[pointer] = leftarray[pointer1]
                pointer += 1
                pointer1 += 1
            else:
                array[pointer] = rightarray[pointer2]
                pointer += 1
                pointer2 += 1
            
        while pointer1 < sizeleft:
            array[pointer] = leftarray[pointer1]
            pointer += 1
            pointer1 += 1
        
        while pointer2 < sizeright:
            array[pointer] = rightarray[pointer2]
            pointer += 1
            pointer2 += 1
        
        return array
    
    def sortArray(self, nums: List[int]) -> List[int]:
        val = self.merge(nums, 0, len(nums) - 1)
        return val


