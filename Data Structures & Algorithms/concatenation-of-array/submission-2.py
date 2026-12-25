class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # new_arr = []
        # n = len(nums)

        # for i in range(2*n):
        #     new_arr.append(0)

        # for i in range(n):
        #     new_arr[i] = nums[i]
        #     new_arr[i+n] = nums[i]         

        # return new_arr    
        return nums+nums