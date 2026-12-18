class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]

        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num, freq in count.items():
            buckets[freq].append(num)

        result = []
        
        for i in range(len(buckets)):
            for num in sorted(buckets[i], reverse=True):
                result.extend([num] * i)
        
        return result