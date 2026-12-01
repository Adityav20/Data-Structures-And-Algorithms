#https://leetcode.com/problems/reverse-linked-list/description/
"""
Given the head of a singly linked list, reverse the list, and return the reversed list.

Example 1:
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]

Example 2:
Input: head = [1,2]
Output: [2,1]

Example 3:
Input: head = []
Output: []
"""
# Each node contains a value and a reference to the next node
class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None

# Converts input array into a linked list
def createLinkedList(arr):
    if not arr:
        return None

    nodes = [ListNode(x) for x in arr]

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    return nodes[0]

# Main Solution
def reverseList(head: ListNode | None) -> ListNode | None:
    curr = head
    prev = None
    while curr != None:
        temp = curr.next
        curr.next = prev
        prev = curr
        curr = temp
    return prev

# Convert linked list into a Python list for printing
def linkedListToList(head):
    result = []

    while head != None:
        result.append(head.val)
        head = head.next

    return result

# Test cases
head1 = createLinkedList([1,2,3,4,5])
head2 = createLinkedList([1, 2])
head3 = createLinkedList([])

print(linkedListToList(reverseList(head1)))
print(linkedListToList(reverseList(head2)))
print(linkedListToList(reverseList(head3)))

#Time Complexity = O(n)
#Space Complexity = O(1)