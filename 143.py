class Solution(object):
    def reorderList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: None Do not return anything, modify head in-place instead.
        """
        # Find the middle node of the linkedlist
        fast = head
        slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # Reverse the Linkedlist from the slow
        prev = None
        while slow:
            next_node = slow.next
            slow.next = prev
            prev = slow
            slow = next_node

        left = head
        right = prev
        dummy = ListNode(0)
        dum = dummy

        while right:
            next_left = left.next      # Save next pointers before rewiring
            next_right = right.next

            dum.next = left            # Reuse existing left node (modifies head in-place)
            dum = dum.next

            if left != right:
                dum.next = right       # Reuse existing right node
                dum = dum.next

            left = next_left
            right = next_right

        dum.next = None                # Crucial: cut off the old tail to prevent a cycle
