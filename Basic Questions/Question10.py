'''Optimal File Merge'''
import heapq

# basically it causes the max Heap complete binary tree
files= [2, 3, 4]

Heap=[]
Sum=0
answer=0
for i in range(len(files)):
    heapq.heappush(Heap,files[i])
while len(Heap)>1:
    value1=heapq.heappop(Heap)
    value2=heapq.heappop(Heap)
    Sum=value1+value2
    heapq.heappush(Heap,Sum)
    answer+=Sum
print(answer)

