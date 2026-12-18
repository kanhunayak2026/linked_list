class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

def cycle(head):
    fast=head
    slow=head
    while fast is not None and fast.next is not None:
        slow=slow.next
        fast=fast.next.next
        if slow==fast:
            return True
    return False
head = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
node5=Node(50)

head.next = node2
node2.next = node3
node3.next = node4
node4.next = node2
print("is it a cycle:",cycle(head))