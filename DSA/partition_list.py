class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        # 2 dummy lists: chote (< x) aur bade (>= x) ke liye
        small_head = ListNode(0)
        large_head = ListNode(0)
        small, large = small_head, large_head
        
        while head:
            if head.val < x:
                # Choti value small mein daalo
                small.next = head
                small = small.next
            else:
                # Badi value large mein daalo
                large.next = head
                large = large.next
            head = head.next
        
        large.next = None # Cycle rokne ke liye
        small.next = large_head.next # Dono lists jodo
        
        return small_head.next

Two-Pointer (Dummy Heads)      tc-O(n) ll traverse once    sc-O(1)  2 dummy nodes & pointers 
