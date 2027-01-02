arr=[5,3,-1,4,10,-3237,-6,8]
print(arr)
def bubble():
    global arr
    for i in range(len(arr)-1):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
print(bubble())            

def insertion():
    global arr
    for i in range(len(arr)-1):
        min_index=i
        for j in range(i,len(arr)-1):
            if arr[min_index]>arr[j]:
                arr[min_index],arr[j]=arr[j],arr[min_index]
    return arr
print(insertion())   

def binary(low,high,key):
    global arr
    if low>high:
        return "key not found"
    mid=(high+low)//2
    if key==arr[mid]:
        return mid
    elif key>arr[mid]:
        return binary(mid+1,high,key)
    else:
        return binary(low,mid-1,key)
print(binary(0,len(arr)-1,5))