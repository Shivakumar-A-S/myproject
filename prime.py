def prime(P):
 count=0
 for i in range(1,P+1):
   if P%i==0:
     count+=1
 
 if count>2:
   print("non Prime")
 else:
   print("Prime")

def primelist(P):
  for i in range(1,P+1):
    if P%i==0:
      print(i,end=" ")

def primeno(p):
  count=0
  for i in range(1,p+1):
    if p%i==0 :
      count+=1
  if count==2:
      return p

def Primelist(p):
  for i in range(2,p+1):
    if primeno(i):
     print(i,end=" ")

#prime(10)
#prime(17)
#primelist(135)
#prime(11)
Primelist(15)
