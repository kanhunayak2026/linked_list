class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def remove_nth(head,n):
    dumpy=Node(0)
    dumpy.next=head
    slow=dumpy
    fast=dumpy
    for _ in range(n+1):
        fast=fast.next
    while fast is not None:
        slow=slow.next
        fast=fast.next
    slow.next=slow.next.next
    return dumpy.next
def travs(head):
    current=head
    while current:
        print(current.data,end=" ")
        current=current.next
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
    
head.next.next.next.next = Node(50)
head1=remove_nth(head,2)
travs(head1)