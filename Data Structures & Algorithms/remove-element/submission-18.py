class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        j = len(nums)

        for i in range(len(nums)):
            if j <= i:
                break
            if nums[i] == val:
                j-=1
                while j > i and nums[j] == val:
                    j-=1
                nums[i], nums[j] = nums[j], nums[i]

        return max(j, 0)    