import math
from typing import List


def findMedianSortedArrays(nums1: List[int], nums2: List[int]) -> float:
    merged_num = nums1
    for num in nums2:
        merged_num.append(num)
    merged_num.sort()
    if len(merged_num) % 2 != 0:
        pos = math.floor(len(merged_num) / 2)
        return merged_num[pos]
    else:
        pos2 = math.floor(len(merged_num) / 2)
        pos1 = pos2 - 1
        return (merged_num[pos1] + merged_num[pos2]) / 2


num1 = [1, 2]
num2 = [3, 4]

print(findMedianSortedArrays(nums1=num1, nums2=num2))
