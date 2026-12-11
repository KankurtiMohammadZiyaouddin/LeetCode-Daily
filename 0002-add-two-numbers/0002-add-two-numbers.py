# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # Create a dummy head node. This makes it much easier to build the result list
        # because we don't have to write special logic for the very first node.
        dummy = ListNode(0)
        current = dummy
        
        carry = 0
        
        # Loop continues as long as there are digits left in l1 or l2, 
        # OR if there is a leftover carry (e.g., 5 + 5 = 10, carry 1 needs a new node)
        while l1 or l2 or carry:
            
            # Get the values. If a list has ended, treat its value as 0.
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            
            # Calculate the sum
            total = val1 + val2 + carry
            
            # Update the carry (e.g., 15 // 10 = 1)
            carry = total // 10
            
            # The digit to store is the remainder (e.g., 15 % 10 = 5)
            new_digit = total % 10
            
            # CRITICAL STEP: Create a new node and attach it to the list
            current.next = ListNode(new_digit)
            
            # Move the 'current' pointer to the newly created node
            current = current.next
            
            # Move to the next nodes in the input lists (if they exist)
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
                
        # The actual result list starts after the dummy node
        return dummy.next