#https://www.geeksforgeeks.org/problems/ceil-in-a-sorted-array/1
"""
Given a sorted array arr[] (which may contain duplicate elements) and an integer x, find the 0-based index of the first element greater than or equal to x. This element is called the ceil of x.

If no such element exists, return -1.

Note: If multiple occurrences of the ceil exist, return the index of its first occurrence.

Example 1:
Input: arr = [1, 2, 8, 10, 11, 12, 19], x = 5
Output: 2
Explanation: Smallest number greater than 5 is 8, whose index is 2.

Example 2:
Input: arr = [1, 2, 8, 10, 11, 12, 19], x = 20
Output: -1
Explanation: No element greater than 20 is found. So output is -1.

Example 3:
Input: arr = [1, 1, 2, 8, 10, 11, 12, 19], x = 0
Output: 0
Explanation: Smallest number greater than 0 is 1, whose indices are 0 and 1. The index of the first occurrence is 0.
"""
def findCeil(arr, x):
    low = 0
    high = len(arr) - 1
    ans = -1

    while low <= high:
        mid = (low + high)//2
        guess = arr[mid]
        if guess >= x:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1

    return ans

arr1 = [1, 2, 8, 10, 11, 12, 19]
x1 = 5

arr2 = [1, 2, 8, 10, 11, 12, 19]
x2 = 20

arr3 = [1, 1, 2, 8, 10, 11, 12, 19]
x3 = 0

print(findCeil(arr1, x1))
print(findCeil(arr2, x2))
print(findCeil(arr3, x3))

# Time Complexity: O(nlogn)
# Space Complexity: O(1)