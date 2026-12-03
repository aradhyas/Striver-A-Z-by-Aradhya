class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [0] * n
        i, j = 0, n - 1
        write = len(result)-1          # where does the first (largest) value go?

        while i<=j:           # when are you done?
            left_sq = nums[i] ** 2
            right_sq = nums[j] ** 2

            if left_sq>right_sq:          # which side wins?
                result[write] = left_sq
                i+=1        # move which pointer, which way?
            else:
                result[write] = right_sq
                j-=1
            write-=1        # which way does the write index move?

        return result