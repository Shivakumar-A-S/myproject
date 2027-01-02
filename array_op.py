C=10
arr=[None]*C

def grow():
    global C , arr
    new_C=2*C
    new_arr=[None]*C
    for i in range(C):
        new_arr[i]=arr[i]
    C=new_C
    arr=new_arr

def insert(index,element):
    global arr, C

    if index>10 or index<-1:
        print("invalid idex")
        return

    last=-1
    for i in range(C):
        if arr[i] is not None:
            last=i

    if last==C-1 and index>C:
        grow()

    for i in range(last+1,index,-1):
         arr[i] = arr[i - 1]

    arr[index]=element

insert(5,10)
print(arr)
insert(5,15)
print(arr)