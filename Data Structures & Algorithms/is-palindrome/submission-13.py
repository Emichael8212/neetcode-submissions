class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        palindrome conditions:
        - reads the same forward and backward
        - case-insensitive
        - ignores non-alphanumeric chars: meaning chars can be alphanumeric

        """
        
        # s = s.replace(" ", "")
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1

            if s[l].lower() != s[r].lower():
                return False
            
            l += 1
            r -= 1

        return True