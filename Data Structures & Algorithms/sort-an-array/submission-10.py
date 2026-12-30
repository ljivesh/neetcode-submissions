class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def merge(arr, l, mid, r):
            left, right = arr[l:mid+1], arr[mid+1:r+1]

            i = 0
            j = 0
            k = l

            while i < len(left) and j < len(right):
                
                if left[i] < right[j]:
                    arr[k] = left[i]
                    k+=1
                    i+=1
                else:
                    arr[k] = right[j]
                    k+=1
                    j+=1

            while i< len(left):
                arr[k] = left[i]
                k+=1
                i+=1

            while j< len(right):
                arr[k] = right[j]
                k+=1
                j+=1


        def mergeSort(arr, l, r):

            if l == r:
                return arr
        
            mid = (l + r)//2

            #Recursively call on the left half
            mergeSort(arr, l, mid)
 
            #Recursively call on the right half
            mergeSort(arr, mid+1, r)

            #merge both halves
            merge(arr, l, mid, r)

            return arr

        return mergeSort(nums, 0, len(nums)-1)    