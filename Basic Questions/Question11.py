import heapq
arr = [7,12,8,10]
Heap=[]
product=1
answer=0
for i in range(len(arr)):
    heapq.heappush(Heap,arr[i])
print(Heap)
while len(Heap)!=0:
    value1=heapq.heappop(Heap)
    value2=Heap[0] if len(Heap)>0 else 0
    product=value1*value2
    answer+=product
print(answer)
print("Jai D Boss 🙏🏻 "*1000000)