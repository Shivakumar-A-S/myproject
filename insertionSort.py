arr=[31,41,59,26,41,58]
def insertion():
    global arr
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1

    while j>=0 and arr[j]<arr[j+1]:
        arr[j+1]=arr[j]
        j=j-1
    arr[j+1]=key
    return arr
#print(insertion())
for h in range(len(arr)):
 for i in range(len(arr)-1):
            if arr[i]>arr[i+1]:
                arr[i],arr[i+1]=arr[i+1],arr[i]
print(arr)