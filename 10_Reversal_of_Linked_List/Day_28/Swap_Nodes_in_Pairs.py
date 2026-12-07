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
def reverse(self, head: ListNode | None, times: int):
    curr = head
    prev = None
    while times:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
        times-=1
    return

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
        for i in range(size-1):
            if right == None:
                break
            right = right.next
        if right:
            nextLeft = right.next
            self.reverse(left,size)
            if prevLeft:
                prevLeft.next = right
            prevLeft = left
            if res == None:
                res = right
            left = nextLeft
        else:
            if prevLeft:
                prevLeft.next = left
            if res == None:
                res = left
            break
    return res
    


head1 = [1,2,3,4]
head2 = []
head3 = [1]
head4 = [1,2,3]

print(swapPairs(head1))
print(swapPairs(head2))
print(swapPairs(head3))
print(swapPairs(head4))