class Solution(object):
    def returnToBoundaryCount(self, nums):
        position = 0
        count = 0

        for i in nums:
            position += i

            if position == 0:
                count += 1

        return count