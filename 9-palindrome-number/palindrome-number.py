
class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Negative numbers cannot be palindromes
        if x < 0:
            return False

        # Numbers ending in 0 cannot be palindromes (except 0)
        if x != 0 and x % 10 == 0:
            return False

        reversed_half = 0

        while x > reversed_half:
            digit = x % 10
            reversed_half = reversed_half * 10 + digit
            x //= 10

        # Handle both even and odd number of digits
        return x == reversed_half or x == reversed_half // 10
