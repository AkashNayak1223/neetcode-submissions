
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        a = []
        nums.sort()

        for p in range(len(nums)):

            if p > 0 and nums[p] == nums[p-1]:
                continue

            left = p + 1
            right = len(nums) - 1

            while left < right:
                total = nums[p] + nums[left] + nums[right]

                if total == 0:
                    a.append([nums[p], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left-1]:
                        left += 1

                    while left < right and nums[right] == nums[right+1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return a
