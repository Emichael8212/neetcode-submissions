class Solution:
    def frequencySort(self, s: str) -> str:
        bucket = [[] for _ in range(len(s) + 1)]

        hash_map = {}
        for char in s:
            hash_map[char] = hash_map.get(char, 0) + 1

        for char, freq in hash_map.items():
            bucket[freq].append(char)

        print(bucket)
        word = []
        for i in range(len(bucket) - 1, 0, -1):
            for char in bucket[i]:
                word.append(char * i)
            
        return "".join(word)