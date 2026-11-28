#https://leetcode.com/problems/first-unique-character-in-a-string/description/
"""
Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.

Example 1:
Input: s = "leetcode"
Output: 0
Explanation: The character 'l' at index 0 is the first character that does not occur at any other index.

Example 2:
Input: s = "loveleetcode"
Output: 2

Example 3:
Input: s = "aabb"
Output: -1
"""
def firstUniqChar(s):
    f = {}
    for i in s:
        f[i] = f.get(i, 0) + 1

    for i in range(len(s)):
        if f[s[i]] == 1:
            return i
    return -1

s1 = "leetcode"
s2 = "loveleetcode"
s3 = "aabb"
s4 = "aabbccdde"

print(firstUniqChar(s1))
print(firstUniqChar(s2))
print(firstUniqChar(s3))
print(firstUniqChar(s4))

#Time Complexity = O(n)
#Space Complexity = O(n)