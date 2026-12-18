class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        - Build a frequency map.
        - Initialize an empty heap.
        - Iterate through the frequency map.
        - Push each tuple into the heap.
        - Maintain a heap of size k.
        - Extract and return the numbers.
        """
        import heapq

        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        heap = []
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))

            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for _, num in heap:
            res.append(num)

        return res