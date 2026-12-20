class Solution:

    def encode(self, strs: List[str]) -> str:
        """
        - have a mechanism where we have a number representing the length
        of the string in the List
        - use a separator character like # and then the string
        - to decode, we read the number and until we reach #, we use the the number
        to read the number of characters

        """
        new_str = []
        for string in strs:
            new_str.append(str(len(string)))
            new_str.append("#")
            new_str.append(string)

        return ''.join(new_str)

    def decode(self, s: str) -> List[str]:
        strings = []

        i = 0
        count = 0

        # Find the delimiter
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1

            # Extract the length
            count = int(s[i:j])
            # Determine the word boundaries
            start = j + 1
            end = start + count

            # Extract and store the word
            strings.append(s[start:end])

            # Move to the next encoded word
            i = end

        return strings
