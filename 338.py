class Solution:
    def countBits(self, n: int) -> list[int]:
        stack = []

        for i in range(n + 1):
            num = i
            count = 0
            while num > 0:
                count += num & 1 # Adds 1 if the last bit is 1, else 0 (same as num % 2)
                num >>= 1 # Integer divide by 2 (same as num //= 2)

            stack.append(count)
            
        return stack
