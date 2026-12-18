# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        #Find the middle node of the LinkedList
        slow = head
        fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        #Reverse the LinkedList from the middle node
        prev = None
        while slow:
            next_node = slow.next
            slow.next = prev
            prev = slow
            slow = next_node

        #Find the maximum sum of the twin nodes
        max_sum = 0
        left = head
        right = prev

        while right:
            total = left.val + right.val
            max_sum = max(total, max_sum) 
            left = left.next
            right = right.next

        return max_sum
        
