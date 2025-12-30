class Node:
    def __init__(self,val):
        self.val=val
        self.next=None
def iterate(head):
    temp=head
    while temp!=None:
        print(temp.val,end=" ")
        temp=temp.next
def insert(idx,newnode,head):
    temp=head
    cnt=1
    while cnt<idx:
        temp=temp.next
        cnt+=1
    temp1=temp.next
    temp.next=newnode
    newnode.next=temp1
def deleteNode(x,head):
    if head is None and head.next is None:
        return None
    if x==0:
        return head.next
    temp=head
    count=0
    while count<x-1 and temp.next!=None:
        temp=temp.next
        count+=1
    if temp.next!=None:
        temp.next=temp.next.next
    return head
head=Node(4)
head.next=Node(6)
head.next.next=Node(20)
head.next.next.next=Node(15)
insert(1,Node(78),head)
insert(2,Node(45),head)
head=deleteNode(0,head)
iterate(head)
        