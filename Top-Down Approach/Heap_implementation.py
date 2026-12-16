from typing import List
class Heap:
    def __init__(self,arr:List=[]):
        self.arr=arr
        self.heap=[]
    def TopBottom(self):
        for i in range(len(self.arr)):
            self.Push(i)
        print(self.heap)
        
    

    def Push(self,k:int):
        self.heap.append(self.arr[k])
        i=len(self.heap)-1
        self.HeapifyUp(i)

    def HeapifyUp(self,i:int):# top-down heapify also called as UpHeapify
        while i>0:
            parent=(i-1)//2
            if self.heap[parent]>self.heap[i]:
                break
            self.heap[i],self.heap[parent]=self.heap[parent],self.heap[i]
            i=parent
    
h=Heap( [3, 5, 4, 2, 9])
h.TopBottom()