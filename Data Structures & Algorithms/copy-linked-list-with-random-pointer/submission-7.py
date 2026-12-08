"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None: return None

        d = {}

        curr = head
        new_head = Node(curr.val)
        d[curr] = new_head
        new_curr = new_head
        while curr.next is not None:
            new_next = Node(curr.next.val)
            d[curr.next] = new_next
            new_curr.next = new_next

            new_curr = new_next
            curr = curr.next
        new_curr.next = None

        curr = head
        while curr is not None:
            if curr.random is None:
                d[curr].random = None
            else:
                d[curr].random = d[curr.random]

            curr = curr.next

        return new_head




