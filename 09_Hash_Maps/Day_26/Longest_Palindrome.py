#https://leetcode.com/problems/longest-palindrome/description/
"""
Given a string s which consists of lowercase or uppercase letters, return the length of the longest palindrome that can be built with those letters.

Letters are case sensitive, for example, "Aa" is not considered a palindrome.

Example 1:
Input: s = "abccccdd"
Output: 7
Explanation: One longest palindrome that can be built is "dccaccd", whose length is 7.

Example 2:
Input: s = "a"
Output: 1
Explanation: The longest palindrome that can be built is "a", whose length is 1.
"""
def longestPalindrome(s):
    have = {}
    odd = False
    ans = 0
    for i in s:
        have[i] = have.get(i, 0) + 1

    for j in have:
        if have.get(j, 0) % 2 == 0: #Adding all the even chars
            ans += have.get(j, 0)
        else:
            odd = True
    
    if odd == False:
        return ans

    for k in have:
        if have.get(k, 0) % 2 == 1: #Adding all the odd chars but in pairs(3->2; 5->4; 7->6)
            ans += have.get(k, 0) - 1
    return ans+1

s1 = "abccccdd"
s2 = "a"
s3 = "aaabbbccccdd"

print(longestPalindrome(s1))
print(longestPalindrome(s2))
print(longestPalindrome(s3))

#Time Complexity = O(n)
#Space Complexity = O(n)