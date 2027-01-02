class Node:
    def __init__(self,data):
        self.data=data
        self.pre=None
        self.next=None  
class DLL:
    def __init__(self):
        self.head=None
        self.tail=None

    def isEmpty(self):
     return self.head is None

    def insert_start(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=self.tail=new_node
        else:
            new_node.next=self.head
            self.head.pre=new_node
            self.head=new_node


d=DLL()