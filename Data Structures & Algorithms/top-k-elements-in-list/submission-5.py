class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        mp = {}

        for num in nums:
            if num in mp:
                mp[num] += 1

            else:
                mp[num] = 1

                
        buckets = [[] for i in range(len(nums))]

        for key in mp:
            buckets[mp[key]-1].append(key) 

        top_k = []

        for i in range(len(buckets)-1, -1, -1):
            for val in buckets[i]:
                if len(top_k) >=k:
                    return top_k
                
                top_k.append(val)    


        return top_k        