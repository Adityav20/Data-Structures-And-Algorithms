#https://leetcode.com/problems/reverse-nodes-in-k-group/description/
"""
Given the head of a linked list, reverse the nodes of the list k at a time, and return the modified list.

k is a positive integer and is less than or equal to the length of the linked list. If the number of nodes is not a multiple of k then left-out nodes, in the end, should remain as it is.

You may not alter the values in the list's nodes, only nodes themselves may be changed.

Example 1:
Input: head = [1,2,3,4,5], k = 2
Output: [2,1,4,3,5]

Example 2:
Input: head = [1,2,3,4,5], k = 3
Output: [3,2,1,4,5]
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

# Reverse the specified number of nodes
def reverse(head, times):
    curr = head
    prev = None
    while times:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
        times -= 1
    return

# Main Solution
def reverseKGroup(head, k):
    if head == None:
        return head

    size = k
    left = head
    prevLeft = None
    right = None
    res = None

    while True:
        right = left

        # Find the last node of the current group
        for i in range(size - 1):
            if right == None:
                break
            right = right.next

        # If a complete group of k nodes exists
        if right:
            # Store the beginning of the next group
            nextLeft = right.next

            # Reverse the current group
            reverse(left, size)

            # Connect the previous group to the reversed group
            if prevLeft:
                prevLeft.next = right

            # Store the last node of the reversed group
            prevLeft = left

            # Store the new head of the linked list
            if res == None:
                res = right

            # Move to the next group
            left = nextLeft

        # If fewer than k nodes remain
        else:
            # Connect the remaining nodes without reversing them
            if prevLeft:
                prevLeft.next = left
            if res == None:
                res = left
            break
    return res


# Convert linked list into a Python list for printing
def linkedListToList(head):
    result = []
    while head != None:
        result.append(head.val)
        head = head.next
    return result

# Test cases
head1 = createLinkedList([1, 2, 3, 4, 5])
head2 = createLinkedList([1, 2, 3, 4, 5])
head3 = createLinkedList([1, 2, 3, 4, 5])
head4 = createLinkedList([1, 2, 3, 4, 5, 6])
head5 = createLinkedList([1])
head6 = createLinkedList([])

print(linkedListToList(reverseKGroup(head1, 2)))
print(linkedListToList(reverseKGroup(head2, 3)))
print(linkedListToList(reverseKGroup(head3, 5)))
print(linkedListToList(reverseKGroup(head4, 3)))
print(linkedListToList(reverseKGroup(head5, 1)))
print(linkedListToList(reverseKGroup(head6, 2)))

# Time Complexity: O(n)
# Space Complexity: O(1)