class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        stack = []
        max_Area = 0

        for i in range(len(heights) + 1):
            if i == len(heights):
                curr_h = 0
            else:
                curr_h = heights[i]

            while stack and curr_h < heights[stack[-1]]:
                h = heights[stack.pop()]

                if stack:
                    w = i - stack[-1] - 1
                else:
                    w = i
                area = h * w
                max_Area = max(area, max_Area)
            
            if i < len(heights):
                stack.append(i)

        return max_Area
