from typing import List
class Heap:
    def __init__(self,arr:List=[]):
        self.arr=arr
        self.heap=[]
    def BottomUp(self):
        self.heap = list(self.arr)
        n=len(self.heap)//2-1
        for i in range(n,-1,-1):
            self.HeapifyDown(i)

        print(self.heap)
    def HeapifyDown(self,i):
        n=len(self.arr)
        while True:
            left=2*i+1
            right=2*i+2
            greatest=i
            if left<n and self.heap[left]>self.heap[greatest]:
                greatest=left
            if right<n and self.heap[right]>self.heap[greatest]:
                greatest=right
            if i==greatest:
                break
            self.heap[greatest],self.heap[i]=self.heap[i],self.heap[greatest]
            i=greatest
        
h=Heap( [3, 5, 4, 2, 9])
h.BottomUp()