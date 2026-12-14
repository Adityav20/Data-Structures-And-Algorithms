#https://leetcode.com/problems/binary-search/description/
"""
Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums. If target exists, then return its index. Otherwise, return -1.

You must write an algorithm with O(log n) runtime complexity.

Example 1:
Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4

Example 2:
Input: nums = [-1,0,3,5,9,12], target = 2
Output: -1
Explanation: 2 does not exist in nums so return -1
"""
def search(nums, target):
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = (low+high)//2
        guess = nums[mid]
        if guess == target:
            return mid
        if guess < target:
            low = mid+1
        else:
            high = mid-1
    return -1

nums1 = [-1,0,3,5,9,12]
target1 = 9

nums2 = [-1,0,3,5,9,12]
target2 = 2

print(search(nums1, target1))
print(search(nums2, target2))

# Time Complexity: O(nlogn)
# Space Complexity: O(1)