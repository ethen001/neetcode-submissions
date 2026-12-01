class Solution:
    def isPalindrome(self, s: str) -> bool:
        sanitized_s = "".join([c.lower() for c in s if c.isalnum()])
        reversed_s = sanitized_s[::-1]
        return sanitized_s == reversed_s
