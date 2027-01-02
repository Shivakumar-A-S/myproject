stack=[None]*5


def push(element):
    global stack
    for i in range(len(stack)):
        if None not in stack:
            print("stack is already full")
            break
        if stack[i]==None and element is not None:
           stack[i]=element
           break
        
    return stack[i]

print(push(10))
print(push(55))
print(push(32))
print(push(43))
print(push(60))
#print(push(10))


def pop():
    global stack
    for i in range(len(stack)-1,-1,-1):
       if stack[i]!=None:
           ele=stack[i]
           stack[i]=None
           
           break
       elif all(x is None for x in stack):
           return None
    return ele

#print(pop())
print(pop())
print(pop())
print(pop())
print(pop())




def isFull():
    return None not in stack
print(isFull())

def isEmpty():
    return all(x is None for x in stack)
print(isEmpty())

def Top():
    global stack
    for j in range(len(stack)-1,-1,-1):
        if stack[j]!=None:
            peek= j
            break
        if all(x is None for x in stack):
             return "stack is empty and top is not defined"
    return peek
def Peek():
    global stack
    for i in range(len(stack)-1,-1,-1):
        if stack[i]!=None:
            top= stack[i]
            break
        if all(x is None for x in stack):
            return "stack is empty and peek is not defined"
    return top

print(Peek())
print(Top())







def paranthisis(para:list[str]):
      sta=[]
      for i in para:
          if i=="(":
              print(push("("))
          elif i==")":
              if len(sta)==0:
                 return True
              
              print(pop())
          return len(sta)==0

print(paranthisis(["(",")","("]))


def Postfix(inp):
     for i in inp:
         if i.isdigit():
             push(int(i))
         else:
             b=pop()
             a=pop()
         if i=="+":
              push(a+b)
         if i=="-":
             push(a-b)
         if i=="*":
             push(a*b)
         if i=="/":
             push(a/b)
     return pop()
print(Postfix("23+3*"))
      