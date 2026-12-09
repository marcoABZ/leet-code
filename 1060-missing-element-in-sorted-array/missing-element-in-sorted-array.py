class Solution:
    def missingElement(self, nums: list[int], k: int) -> int:
        i, j = 0, len(nums) - 1
        missing = (nums[j] - nums[i] - 1) - (len(nums) - 2)

        if missing < k:
            return nums[-1] + (k - missing)

        while i <= j:
            mid = i + ((j - i) // 2)
            missing = nums[mid] - nums[0] - mid

            if missing < k:
                i = mid + 1
            else:
                j = mid - 1

        prev_missing = (nums[i-1] - nums[0] - 1) - (i - 2)
        return nums[i-1] + (k - prev_missing)