class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        - create a hash set for look ups of previously seen nums
        - 
        """
        seen = set(nums)
        longest = 0

        for num in seen:
            if num - 1 not in seen:
                count = 1

                while num + count in seen:
                    count += 1

                longest = max(longest, count)
                
        return longest