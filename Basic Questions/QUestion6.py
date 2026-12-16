import heapq
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None

class Solution:
    def mergeKLists(self, arr:Node):
        Heap=[]
        n=len(arr)
        if not arr:
            return None
        if len(arr)==1:
            return arr[0]
        i=0
        for linkedlists in arr:
            temp=linkedlists
            while temp is not None:
                heapq.heappush(Heap,temp.data)
                temp=temp.next
        

        final=self.mergeThings(Heap)
        list=[]
        temp=final#final is not considering as entire linkedlists its just a head that i am assigning with temp
        while temp is not None:
            list.append(temp.data)
            temp=temp.next
        print(list) # working really fine
    def mergeThings(self,Heap):
        Dummy=Node(0)
        tail=Dummy
        while len(Heap)!=0:
            poped=Node(heapq.heappop(Heap))
            
            tail.next=poped
            tail=tail.next

        return Dummy.next#we cant return tail.next tail is moving ..but dummy is sticked somewhere at 0 right thats why dummy.next
        

l1=Node(1)
l1.next=Node(3)
l1.next.next=Node(7)
l2=Node(2)
l2.next=Node(4)
l2.next.next=Node(8)
l3=Node(9)


o=Solution()

o.mergeKLists([l1,l2,l3])