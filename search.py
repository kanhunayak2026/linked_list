#Search for an element
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def search(head,target):
    current=head
    while current is not None:
        if current.data==target:
            return True
        current=current.next
    return False
head=Node(110)
head.next=Node(102)
head.next.next=Node(390)
print(search(head,10))
print(search(head,110))
print("kanhu nayak")

class hagu:
    def __init__(self,data):
        self.data=data
        self.next=None

def search1(head,target):
    current=head
    while current is not None:
        if current.data==target:
            return True
        current=current.next
    return None
    
head=hagu(79)
head.next=hagu(90)
head.next.next=hagu(60)
print(search1(head,90))
