class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        # 32-bit integer overflow edge case handle karo
        if dividend == -2**31 and divisor == -1:
            return 2**31 - 1

        # Final sign check karo (alag signs matlab negative)
        is_negative = (dividend < 0) ^ (divisor < 0)

        # Positive values ke saath kaam karo
        a, b = abs(dividend), abs(divisor)
        quotient = 0

        # Jab tak dividend divisor se bada ya barabar hai
        while a >= b:
            temp_divisor = b
            multiple = 1
            # Divisor ko double karte raho jab tak dividend se chota rahe
            while a >= (temp_divisor << 1):
                temp_divisor <<= 1
                multiple <<= 1
            # Bada multiple minus karo aur quotient update karo
            a -= temp_divisor
            quotient += multiple

        return -quotient if is_negative else quotient


Bit Manipulation + Exponential Search (Binary Lifting)

tc- O(log power 2 n) outer loop dividend adha krta(logn)inner loop divisor double (logn)             sc-O(1) fixed variables    

divisor ko << 1 se double krte ja, sabse bada multiple dividend se minus karke quotient me add
