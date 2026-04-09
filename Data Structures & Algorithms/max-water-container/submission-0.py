class Solution:
    def maxArea(self, heights: List[int]) -> int:
        most = 0
        l, r = 0, len(heights) -1
        while l < r:
            area = (r-l) * min(heights[r], heights[l])
            most = max(area, most)
            if heights[r] < heights[l]:
                r = r - 1
            else:
                l += 1

        return most