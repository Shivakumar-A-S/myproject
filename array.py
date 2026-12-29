C=10
array=[None]*C
def grow():
    global array ,C 
    new_C=C*2
    new_array=[None]*new_C
    for i in range(C):
        new_array[i]=array[i]
    array=new_array
    C=new_C

def insert(index,element):
  global array ,C
  if index<0 or index>C-1:
     print("inddex error")
     return

  last=-1
  for i in range(C):
     if array[i]==None:
        last=i
        break
  
  if last==-1:
     last=C
     print("the array is full")
     grow()
  if index==None:
     array[index]=element
  else:
    for i in range(C-1,index,-1):
        array[i]=array[i-1]
  array[index]=element
  print(array)

insert(5,13)
insert(1,1)
insert(2,12)
insert(3,3)
insert(4,11)
insert(5,2)
insert(6,5)
insert(1,15)
insert(1,0)
insert(0,9)
insert(1,4)
