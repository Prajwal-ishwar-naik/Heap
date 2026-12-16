
'''minimum cost of ropes'''

''''''
import heapq
arr=  [4, 2, 7, 6, 9]
Heap=[]
Answer=0
Sum=0
for i in range(len(arr)):
    heapq.heappush(Heap,arr[i])
while len(Heap)>1:
    value1=heapq.heappop(Heap)
    value2=heapq.heappop(Heap)
    Sum=value1+value2
    
    heapq.heappush(Heap,Sum)
    Answer+=Sum

print(Answer)
