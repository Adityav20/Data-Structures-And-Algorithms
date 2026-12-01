#https://leetcode.com/problems/reverse-linked-list-ii/description/
"""
Given the head of a singly linked list and two integers left and right where left <= right, reverse the nodes of the list from position left to position right, and return the reversed list.

Example 1:
Input: head = [1,2,3,4,5], left = 2, right = 4
Output: [1,4,3,2,5]

Example 2:
Input: head = [5], left = 1, right = 1
Output: [5]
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
def reverseBetween(head: ListNode | None, left: int, right: int) -> ListNode | None:
    if head == None:
        return head

    if left == right:
        return head

    before = None
    t = head
    pos = 1

    #Move t to the left position
    #before will point to the node before t
    while pos < left:
        before = t
        t = t.next
        pos += 1

    curr = t
    prev = None

    #Number of nodes that need to be reversed
    times = right - left + 1

    #Reverse the required portion
    while times > 0:
        n = curr.next
        curr.next = prev
        prev = curr
        curr = n
        times -= 1

    #Connect the end of reversed portion
    #to the remaining linked list
    t.next = curr

    #If left is not 1, connect the previous part
    #to the reversed portion
    if before:
        before.next = prev
        return head

    #If left == 1, prev becomes the new head
    return prev

#Convert linked list into a Python list for printing
def linkedListToList(head):
    result = []

    while head != None:
        result.append(head.val)
        head = head.next

    return result

# Test cases
head1 = createLinkedList([1, 2, 3, 4, 5])
head2 = createLinkedList([5])
head3 = createLinkedList([3, 5])
head4 = createLinkedList([1, 2, 3])

print(linkedListToList(reverseBetween(head1, 2, 4)))
print(linkedListToList(reverseBetween(head2, 1, 1)))
print(linkedListToList(reverseBetween(head3, 1, 2)))
print(linkedListToList(reverseBetween(head4, 2, 3)))

# Time Complexity: O(n)
# Space Complexity: O(1)