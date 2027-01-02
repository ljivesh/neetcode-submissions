class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix_product_arr = []

        for num in nums:
            if len(prefix_product_arr) == 0:
                prefix_product_arr.append(num)
                continue

            prev = prefix_product_arr[len(prefix_product_arr)-1]
            prefix_product_arr.append(prev*num)


        postfix_product_arr = [1 for i in range(len(nums))]

        for i in range(len(nums)-1, 0, -1):
            if i == len(nums)-1:
                postfix_product_arr[i] = nums[i]
                continue

            next = postfix_product_arr[i+1]
            postfix_product_arr[i] = next * nums[i]

        output_arr = [1 for i in range(len(nums))]

        for i in range(len(nums)):

            prefix = 1 if i ==0 else prefix_product_arr[i-1]
            postfix = 1 if i==len(nums)-1 else postfix_product_arr[i+1]

            output_arr[i] = prefix*postfix


        return output_arr          