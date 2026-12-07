class Solution:
    def hammingWeight(self, n: int) -> int:
        if n == 0:
            return 0
            
        ans = ""
        bits = []
        while n > 0:
            bits.append(str(n % 2))
            n = n // 2
            
        ans = "".join(bits[::-1])

        count = 0
        for ch in ans:
            if ch == '1':
                count += 1

        return count
