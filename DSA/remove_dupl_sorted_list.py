class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Pointer ko head par set karo
        curr = head
        
        # Jab tak current aur next node exist karte hain
        while curr and curr.next:
            # Agar current aur next ki value same hai, toh duplicate skip karo
            if curr.val == curr.next.val:
                curr.next = curr.next.next
            else:
                # Warna pointer ko aage badhao
                curr = curr.next
                
        # Updated list ka head return karo
        return head

#In-Place Pointer Manipulation       tc- O(n) hr node once visit      sc- O(1) only pointers modify
