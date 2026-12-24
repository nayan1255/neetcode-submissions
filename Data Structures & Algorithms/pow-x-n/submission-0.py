class Solution:
    def myPow(self, x: float, n: int) -> float:
        # 1. Base case: anything to the power of 0 is 1
        if n == 0:
            return 1
        
        if x == 0:
            return 0
        
        # 2. Negative exponent: flip x to 1/x and make n positive
        if n < 0:
            return 1 / self.myPow(x, -n)
        
        # 3. Recursive step: calculate half the power once
        half = self.myPow(x, n // 2)
        
        # 4. Combine results based on whether n is even or odd
        if n % 2 == 0:
            return half * half
        else:
            return x * half * half
