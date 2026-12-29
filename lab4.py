size=5
lq=[None]*size
lrare=0
lfront=0

def isEmpty():
    return lfront==lrare

def isFull():
    return lrare==size

def lenque(ele):
    global lrare
    if isFull()==True:
        print("over flow")
        return False
    lq[lrare]=ele 
    lrare+=1
    return ele
print(lenque(12))
print(lenque(1))
print(lenque(2))
print(lenque(21))
print(lenque(5))
print(lenque(32))
print(lq)

def ldeque():
    global lfront
    if isEmpty()==True:
        print("under flow")
        return None
    a=lq[lfront]
    lq[lfront]=None
    lfront+=1
    return a

print(ldeque())
print(ldeque())
print(ldeque())
print(ldeque())
#print(ldeque())
#print(ldeque())
print(lq)


def lpeek():
    if isEmpty()==True:
        print("que is empty")
        return None
    return lq[lfront]
print(lpeek())



cq=[None]*size
cfront=0
crare=0
count=0

def cisEmpty():
    return count ==0

def cisFull():
    return count==size

def cenque(ele):
    global count , crare
    if cisFull()==True:
        print("oevr flow")
        return False
    cq[crare]=ele
    count+=1
    crare=(crare+1)%size
    return ele

def cdeque():
    global count , cfront
    if cisEmpty()==True:
        print("under flow")
        return None
    ele=cq[cfront]
    cq[cfront]=None
    count-=1
    cfront=(cfront+1)%size
    return ele 

def cpeek():
    if cisEmpty()==True:
        print("queue is empty")
        return None
    return cq[cfront]

print(cenque(1))
print(cenque(2))
print(cenque(4))
print(cenque(6))
# print(cenque(3))
# print(cenque(2))

print(cdeque())
print(cdeque())
print(cdeque())
print(cq)
print(cenque(3))
print(cenque(2))
print(cq)






