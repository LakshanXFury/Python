from node import Node

a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)

a.next = b
b.next = c
c.next = d

head = a

def traverse(head):
    curr = head
    while curr != None:
        print(curr.data, end="")
        curr = curr.next

traverse(head)

print()


# Insert in Linkedlist

# Beginning
newNode1 = Node(5)
newNode1.next = head
head = newNode1 # This is the new head now

# In the Last
newNode2 = Node(6)
curr = head
while curr.next != None:
    curr = curr.next
curr.next = newNode2

# Insert in the Kth Index
newNode3 = Node(7)

def Kth_Index(k):
    curr = head
    for i in range(k - 1):
        curr = curr.next
    newNode3.next = curr.next # Point new node to what comes AFTER curr: 7 → 2
    curr.next = newNode3 # Point curr to new node: 1 → 7

Kth_Index(2)

traverse(head)


## For Deletion just skip it, dont need to remove it

# Circular Linked List:

def circular_linked_list(head):
    curr = head
    while True:
        print(curr.data, end="")
        curr = curr.next
        if curr == head:
            break


curr = head
while curr.next != None:
    curr = curr.next
curr.next = head  # make it circular ✅


circular_linked_list(head)
