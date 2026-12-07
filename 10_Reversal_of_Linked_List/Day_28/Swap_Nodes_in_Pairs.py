#https://leetcode.com/problems/swap-nodes-in-pairs/description/
"""
Given a linked list, swap every two adjacent nodes and return its head. You must solve the problem without modifying the values in the list's nodes (i.e., only nodes themselves may be changed.)

Example 1:
Input: head = [1,2,3,4]
Output: [2,1,4,3]

Example 2:
Input: head = []
Output: []

Example 3:
Input: head = [1]
Output: [1]

Example 4:
Input: head = [1,2,3]
Output: [2,1,3]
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
def swapPairs(head):
    if head == None:
        return head

    size = 2
    left = head
    prevLeft = None
    right = None
    res = None

    while True:
        right = left

        # Find the last node of the current pair
        for i in range(size - 1):
            if right == None:
                break
            right = right.next

        # If a complete pair exists
        if right:
            # Store the beginning of the next pair
            nextLeft = right.next

            # Reverse the current pair
            reverse(left, size)

            # Connect the previous pair to the reversed pair
            if prevLeft:
                prevLeft.next = right

            # Store the last node of the reversed pair
            prevLeft = left

            # Store the new head of the linked list
            if res == None:
                res = right

            # Move to the next pair
            left = nextLeft

        # If fewer than two nodes remain
        else:
            # Connect the remaining node, if any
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
head1 = createLinkedList([1, 2, 3, 4])
head2 = createLinkedList([])
head3 = createLinkedList([1])
head4 = createLinkedList([1, 2, 3])
head5 = createLinkedList([1, 2, 3, 4, 5])
head6 = createLinkedList([1, 2])

print(linkedListToList(swapPairs(head1)))
print(linkedListToList(swapPairs(head2)))
print(linkedListToList(swapPairs(head3)))
print(linkedListToList(swapPairs(head4)))
print(linkedListToList(swapPairs(head5)))
print(linkedListToList(swapPairs(head6)))

# Time Complexity: O(n)
# Space Complexity: O(1)