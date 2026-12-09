class Solution:
    def missingElement(self, nums: list[int], k: int) -> int:
        missing = 0
        prev = nums[0] - 1

        for n in nums:
            if missing + n - prev - 1 >= k:
                return prev + (k - missing)
            
            missing += n - prev - 1
            prev = n
        
        return prev + (k - missing)