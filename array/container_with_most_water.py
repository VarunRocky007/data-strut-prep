from typing import List


def maxArea(height: List[int]) -> int:
    max_area = 0
    first_max_height = height[0]
    second_line_height = height[len(height) - 1]
    index_j = len(height) - 1
    index = 0
    while index != index_j:
        area = min(second_line_height, first_max_height) * (index_j - index)
        if max_area < area:
            max_area = area
        if first_max_height < second_line_height:
            index += 1
            first_max_height = height[index]
        else:
            index_j -= 1
            second_line_height = height[index_j]
    return max_area


print(maxArea(height=[1, 1]))
