
class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        ans = []

        for i in nums:
            c = 0

            for j in nums:
                if j < i:
                    c += 1

            ans.append(c)

        return ans


# Testing your solution
obj = Solution()

nums = [8, 1, 2, 2, 3]

print(obj.smallerNumbersThanCurrent(nums))
