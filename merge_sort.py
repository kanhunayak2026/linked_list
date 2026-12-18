class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def merge_sorted(list1,list2):
    
    dumpy=Node(0)
    tail=dumpy
    while list1 is not None and list2 is not None:
        if list1.data<=list2.data:
            
            tail.next=list1
            list1=list1.next
        else:

            tail.next=list2
            list2=list2.next
        tail=tail.next
    if list1 is not None:

        tail.next=list1
    else:
        tail.next=list2
    return dumpy.next
def travs(head):
    current=head
    while current:
        print(current.data,end=" ")
        current=current.next
list1=Node(10)
list1.next=Node(30)
list1.next.next=Node(50)

list2=Node(20)
list2.next=Node(40)
list2.next.next=Node(60)
merge_head=merge_sorted(list1,list2)
travs(merge_head)