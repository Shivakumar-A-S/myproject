class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class CLL:
    def __init__(self):
        self.tail=None
        self.head=None
    
    def isEmpty(self):
        return self.head is None

    def length(self):
        if self.isEmpty() is True:
            return 0

        count=1
        curr=self.head.next
        while curr is not self.head:
            count+=1
            curr=curr.next
        return count

    def insert_start(self,data):
        new_node=Node(data)
        if self.isEmpty() is True:
            self.head=self.tail=new_node
            self.tail.next=new_node

        else:
            new_node.next=self.head
            self.tail.next=new_node
            self.head=new_node

    def insert_end(self,data):
        new_node=Node(data)
        if self.isEmpty() is True:
            self.head=self.tail=new_node
            self.tail.next=new_node
        else:
            self.tail.next=new_node
            new_node.next=self.head
            self.tail=new_node

    def insert_pos(self,data,index):
        n=self.length()
        new_node=Node(data) 
        if index<1 or index>n+1:
            return "invalid index"

        if index==1:
            return self.insert_start(data)
        
        
        if self.isEmpty() is True:
            return self.insert_start(data)
        
        else:
            temp=self.head
            for i in range(index-2):
                temp=temp.next
            new_node.next=temp.next
            temp.next=new_node
        return new_node.data

    def delete_start(self):
        if self.head is None:
            return "empty list"

        removed=self.head.data
        if self.head is self.tail:
            self.head=self.tail=None
            return removed
        self.head=self.head.next
        self.tail.next=self.head
        return removed

    def delete_end(self):
          if self.head is None:
            return "empty list"

          removed=self.tail.data      
          if self.head is self.tail:
            self.head=self.tail=None
            return removed

          temp=self.head
          while temp.next is not self.tail:
              temp=temp.next
          temp.next=self.head
          self.tail=temp
          return removed
    

