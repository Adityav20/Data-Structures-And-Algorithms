#https://leetcode.com/problems/maximum-number-of-balloons/description/
"""
Given a string text, you want to use the characters of text to form as many instances of the word "balloon" as possible.

You can use each character in text at most once. Return the maximum number of instances that can be formed.

Example 1:
Input: text = "nlaebolko"
Output: 1

Example 2:
Input: text = "loonbalxballpoon"
Output: 2

Example 3:
Input: text = "leetcode"
Output: 0
"""
def maxNumberOfBalloons(text):
    have = {}
    for i in text:
        have[i] = have.get(i, 0) + 1
    return min(have.get("b", 0),have.get("a", 0),have.get("l", 0) // 2,have.get("o", 0) // 2,have.get("n", 0))

text1 = "nlaebolko"
text2 = "loonbalxballpoon"
text3 = "leetcode"

print(maxNumberOfBalloons(text1))
print(maxNumberOfBalloons(text2))
print(maxNumberOfBalloons(text3))

#Time Complexity = O(n)
#Space Complexity = O(n)