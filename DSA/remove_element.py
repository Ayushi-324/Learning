class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        # k track karega valid elements ka index
        k = 0
        
        for i in range(len(nums)):
            # Agar element val ke barabar nahi hai, toh aage shift karo
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
                
        # Valid elements ka total count return karo
        return k

two pointer approach     tc- O(N) arr traverse once    sc-O(1)
