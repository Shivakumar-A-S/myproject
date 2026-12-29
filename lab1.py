class arrayop:
    def __init__(self,capacity):
        self.capacity=capacity
        self.arr=[None]*self.capacity
        self.size=0
    def insert(self,index,element):
        global arr
        if self.capacity==self.size:
            print("over flow array is full")
            return
        if index<0 and index>self.capacity:
            print("invalid index")
            return
        i=self.size
        while i>index:
            self.arr[i]=self.arr[i-1]
        self.arr[index]=element
        self.size+=1
        return self.arr
    def traverse(self):
        for i in self.arr:
            print(i,end=" ")
s=arrayop(5)
print(s.insert(2,6))
print(s.insert(1,6))
print(s.insert(0,4))
print(s.insert(4,3))
print(s.insert(3,6))
print(s.traverse())