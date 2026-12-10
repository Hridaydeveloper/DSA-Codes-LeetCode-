class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        # 1. Handle 32-bit overflow
        if dividend == -2147483648 and divisor == -1:
            return 2147483647

        is_negative = (dividend < 0) != (divisor < 0)

        dividend = abs(dividend)
        divisor = abs(divisor)
        ans = 0

        while dividend >= divisor:
            temp = divisor
            multiple = 1
            while dividend >= (temp << 1):
                temp <<= 1
                multiple <<= 1
            dividend -= temp
            ans += multiple

        if is_negative:
            return -ans
        else:
            return ans
