import heapq
arr1 = [1, 1, 2]
arr2= [1, 2, 3]
k = 2
Heap=[]
n=len(arr2)
for i in range(len(arr1)):
    j=0

    while j<n:
        Sum=arr1[i]+arr2[j]
        
        if len(Heap)<k:
            heapq.heappush(Heap,[-Sum,[arr1[i],arr2[j]]])
        
        elif -Heap[0][0]>=Sum:
            heapq.heappop(Heap)
            heapq.heappush(Heap,[-Sum,[arr1[i],arr2[j]]])
        j+=1
final_answer=[]
print(Heap)
while len(Heap)!=0:
    Sum,lists=heapq.heappop(Heap)
    final_answer.append(lists)
print(final_answer[::-1])
    
