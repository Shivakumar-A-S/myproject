C = 10
arr = [None] * C

def grow():
    global arr, C
    new_C = C * 2
    new_arr = [None] * new_C
    for i in range(C):
        new_arr[i] = arr[i]
    arr = new_arr
    C = new_C

def insert(index, element):
    global arr, C

    # Valid range: 0..C (index == C means "just past the end", which triggers growth)
    if index < 0 or index > C:
        print("Invalid index")
        return

    # Find last occupied position
    last = -1
    for i in range(C):
        if arr[i] is not None:
            last = i

    # Grow if the shift would run off the end, or index is past capacity
    if last == C - 1 or index >= C:
        grow()

    # Shift elements right to make room
    for i in range(last + 1, index, -1):
        arr[i] = arr[i - 1]

    arr[index] = element


insert(4, 10)
print(arr)

insert(4, 5)
print(arr)

