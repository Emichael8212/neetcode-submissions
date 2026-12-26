class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        max_num_1 = 0
        counter = 0

        for num in nums:
            
            if num == 0:
                max_num_1 = max(max_num_1, counter) 
                counter = 0
        
            else:
                counter += 1
                max_num_1 = max(max_num_1, counter) 
        return max_num_1