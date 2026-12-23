class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        initial brute force approach leading to a TLE
        max_area = 0

        for l in range(len(heights)):
            r = 1
            while r < len(heights):
                area =  min(heights[l], heights[r]) * (r - l)
                max_area = max(area, max_area)
                r += 1
        """
        l, r = 0, len(heights) - 1
        max_area = 0

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            max_area = max(area, max_area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1


        return max_area