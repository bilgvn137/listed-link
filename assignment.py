# You can remove 'pass' if you written code in the function
# Each node is a list: [Data, Pointer]. A pointer of -1 means "points to nothing".

# Exercise 1
LinkedList = []
FirstNode = -1
FirstEmpty = 0
# Write code here to fill LinkedList with 6 nodes (see README)
for i in range(6):
    if i == 5:
        LinkedList.append([-1, -1])
    else:
        LinkedList.append([-1, i + 1])


def IsEmpty():
    # Write your code here
    return FirstNode == -1


def IsFull():
    # Write your code here
    return FirstEmpty == -1


# Exercise 2
def Traverse():
    # Write your code here
    Result = []
    Current = FirstNode
    while Current != -1:
        Result.append(LinkedList[Current][0])
        Current = LinkedList[Current][1]
    return Result


# Exercise 3
def Search(Data):
    # Write your code here
    Current = FirstNode
    while Current != -1:
        if LinkedList[Current][0] == Data:
            return Current
        Current = LinkedList[Current][1]
    return -1


def CountNodes():
    # Write your code here
    Count = 0
    Current = FirstNode
    while Current != -1:
        Count += 1
        Current = LinkedList[Current][1]
    return Count


# Exercise 4
def InsertFront(Data):
    # Write your code here
    global FirstNode, FirstEmpty
    if IsFull():
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = FirstNode
    FirstNode = NewNode
    return True


# Exercise 5
def InsertEnd(Data):
    # Write your code here
    global FirstNode, FirstEmpty
    if IsFull():
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = -1
    if IsEmpty():
        FirstNode = NewNode
    else:
        Current = FirstNode
        while LinkedList[Current][1] != -1:
            Current = LinkedList[Current][1]
        LinkedList[Current][1] = NewNode
    return True
