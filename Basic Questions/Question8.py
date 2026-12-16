import heapq
nums =  [[4, 7, 9, 12, 15], 
        [0, 8, 10, 14, 20], 
        [6, 12, 16, 30, 50]]

k=len(nums)
max_value=float("-inf")
Heap=[]
for i in range(k):
    heapq.heappush(Heap,(nums[i][0],i,0))
    max_value=max(max_value,nums[i][0])
best_range=[0,float("inf")] # highest minimum and highest maximum has been stored at initial stage
while len(Heap)!=0:
    minimum_one,row,col=heapq.heappop(Heap)
    if max_value-minimum_one < best_range[1]-best_range[0]:
        best_range=[minimum_one,max_value]
    
    if col+1<len(nums[row]):
        heapq.heappush(Heap,(nums[row][col+1],row,col+1))
        max_value=max(max_value,nums[row][col+1])
    else:
        break
print(best_range)
    




