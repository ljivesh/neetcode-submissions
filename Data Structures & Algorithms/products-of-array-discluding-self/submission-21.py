class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        output_arr = [1 for i in range(len(nums))]

        prefix = 1

        for i in range(len(nums)):
            if i==0:
                continue

            prefix *= nums[i-1]
            output_arr[i] *= prefix

        postfix = 1

        for i in range(len(nums)-1, -1, -1):
            if i == len(nums)-1:
                continue

            postfix *= nums[i+1]
            output_arr[i] *= postfix        


        return output_arr    