class Node:

    def __init__(self,data):
        self.data=data
        self.next=None

    
def reverse(head):
    previous=None
    current=head
    while current is not None:
        next_node=current.next
        current.next=previous
        previous=current
        current=next_node
    return previous
def travs(head):
    current=head
    while current:
        print(current.data,end=" ")
        current=current.next


head=Node(10)
head.next=Node(20)
head.next.next=Node(30)
head=reverse(head)
travs(head)
