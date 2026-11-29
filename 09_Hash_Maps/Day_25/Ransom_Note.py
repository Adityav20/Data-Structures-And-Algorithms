#https://leetcode.com/problems/ransom-note/description/
"""
Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.

Example 1:
Input: ransomNote = "a", magazine = "b"
Output: false

Example 2:
Input: ransomNote = "aa", magazine = "ab"
Output: false

Example 3:
Input: ransomNote = "aa", magazine = "aab"
Output: true
"""
def canConstruct(ransomNote, magazine):
    r = {}
    m = {}
    ans = False
    for i in ransomNote:
        r[i] = r.get(i, 0) + 1
    for j in magazine:
        m[j] = m.get(j, 0) + 1
    for k in ransomNote:
        if r[k] > m.get(k, 0):
            return False
    return True

ransomNote1 = "a"
magazine1 = "b"

ransomNote2 = "aa"
magazine2 = "ab"

ransomNote3 = "aa"
magazine3 = "aab"

print(canConstruct(ransomNote1, magazine1))
print(canConstruct(ransomNote2, magazine2))
print(canConstruct(ransomNote3, magazine3))

#Time Complexity = O(n)
#Space Complexity = O(n)