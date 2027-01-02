class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Insert at specified position
    def insert_position(self, pos, data):

     if pos < 0:
        print("Invalid position")
        return

     new_node = Node(data)

     if pos == 0:
        new_node.next = self.head
        self.head = new_node
        return

     temp = self.head

     for i in range(pos - 1):
        if temp is None:
            print("Position out of range")
            return
        temp = temp.next

     if temp is None:
        print("Position out of range")
        return

     new_node.next = temp.next
     temp.next = new_node

    # Delete a node by value
    def delete(self, key):
        temp = self.head

        if temp and temp.data == key:
            self.head = temp.next
            return

        prev = None
        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            print("Element not found")
            return

        prev.next = temp.next

    # Search
    def search(self, key):
        temp = self.head
        count=0
        while temp:
            count+=1
            if temp.data == key:  
                return f"{True} in position {count}"
            temp = temp.next

        return False

    # Traversal
    def traverse(self):
     if self.head is None:
        print("List is empty")
        return

     temp = self.head

     while temp:
        print(temp.data, end=" -> ")
        temp = temp.next

     print("None")
    # Reverse
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev


# Driver Code
ll = SinglyLinkedList()

ll.insert_beginning(20)
ll.insert_beginning(10)

ll.insert_end(30)
ll.insert_end(40)

print("List after insertion:")
ll.traverse()

ll.insert_position(2, 25)
print("After inserting 25 at position 2:")
ll.traverse()

print("Searching 30:", ll.search(30))

ll.delete(25)
print("After deleting 25:")
ll.traverse()

ll.reverse()
print("After reversal:")
ll.traverse()