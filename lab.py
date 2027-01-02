class ArrayADT:

    def __init__(self, capacity):
        self.capacity = capacity
        self.arr = [None] * capacity
        self.size = 0

    # Traversal
    def traverse(self):
        if self.size == 0:
            print("Array is empty")
            return

        for i in range(self.size):
            print(self.arr[i], end=" ")
        print()

    # Insertion
    def insert(self, index, value):
        if self.size == self.capacity:
            print("Array is full")
            return

        if index < 0 or index > self.size:
            print("Invalid index")
            return

        for i in range(self.size, index, -1):
            self.arr[i] = self.arr[i - 1]

        self.arr[index] = value
        self.size += 1

    # Deletion
    def delete(self, index):
        if index < 0 or index >= self.size:
            print("Invalid index")
            return

        for i in range(index, self.size - 1):
            self.arr[i] = self.arr[i + 1]

        self.arr[self.size - 1] = None
        self.size -= 1

    # Updating
    def update(self, index, value):
        if index < 0 or index >= self.size:
            print("Invalid index")
            return

        self.arr[index] = value

    # Linear Search
    def linear_search(self, target):
        for i in range(self.size):
            if self.arr[i] == target:
                return i

        return -1

    # Binary Search (requires sorted array)
    def binary_search(self, target):
        low = 0
        high = self.size - 1

        while low <= high:
            mid = (low + high) // 2

            if self.arr[mid] == target:
                return mid

            elif target > self.arr[mid]:
                low = mid + 1

            else:
                high = mid - 1

        return -1


# Main program
a = ArrayADT(5)

a.insert(0, 10)
a.insert(1, 20)
a.insert(2, 30)
a.insert(3, 40)

print("Array elements:")
a.traverse()

print("Linear Search:", a.linear_search(30))

a.update(2, 35)
print("After updating:")
a.traverse()

a.delete(1)
print("After deletion:")
a.traverse()