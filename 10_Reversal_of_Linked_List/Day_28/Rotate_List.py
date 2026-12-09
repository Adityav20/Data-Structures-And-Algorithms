#https://leetcode.com/problems/rotate-list/description/
"""
Given the head of a linked list, rotate the list to the right by k places.

Example 1:
Input: head = [1,2,3,4,5], k = 2
Output: [4,5,1,2,3]

Example 2:
Input: head = [0,1,2], k = 4
Output: [2,0,1] 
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
def rotateRight(head: ListNode | None, k: int) -> ListNode | None:
    if head == None or k == 0:
        return head

    n = 1
    last = head

    # Calculate the length and find the last node
    while last.next != None:
        n += 1
        last = last.next

    # Remove unnecessary full rotations
    k = k % n
    #if n = k then k%n==0
    if k == 0:
        return head

    middle = head
    newHead = None

    # Find the new last node (n-k)th node
    for i in range(n-k-1):
        middle = middle.next

    # Store the new head
    newHead = middle.next

    # Connect the last node to the original head
    last.next = head

    # Break the circular linked list
    middle.next = None

    return newHead

# Convert linked list into a Python list for printing
def linkedListToList(head):
    result = []
    while head != None:
        result.append(head.val)
        head = head.next
    return result

# Test cases
head1 = createLinkedList([1, 2, 3, 4, 5])
head2 = createLinkedList([0, 1, 2])
head3 = createLinkedList([1])
head4 = createLinkedList([])
head5 = createLinkedList([1, 2, 3, 4, 5])
head6 = createLinkedList([1, 2, 3, 4, 5])

print(linkedListToList(rotateRight(head1, 2)))
print(linkedListToList(rotateRight(head2, 4)))
print(linkedListToList(rotateRight(head3, 5)))
print(linkedListToList(rotateRight(head4, 2)))
print(linkedListToList(rotateRight(head5, 5)))
print(linkedListToList(rotateRight(head6, 0)))

# Time Complexity: O(n)
# Space Complexity: O(1)