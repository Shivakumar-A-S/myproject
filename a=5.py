arr=[1,8,23,3,4,5]
def bubble():
    global arr
    for i in range(len(arr)-1):
        swapped=False
        for j in range(len(arr)-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swapped=True
        if not swapped:
          break
   
    return arr

def selection():
    global arr
    for i in range(len(arr)-1):
        f_index=i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[f_index]:
                f_index=j
        arr[i],arr[f_index]=arr[f_index],arr[i]
            
    return arr

print(selection())

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        for i in range(len(nums)-1):
          max1=nums[i]
          if nums[i]<nums[i+1]:
            max1=nums[i+1]
          if nums[i]<nums[i+1]: 
             if nums[i]<max:
               max2=nums[i+1]
        return max1+max2
C=Solution()
C.maxSubArray([1,-2,3,4,-9])








print(bubble())

