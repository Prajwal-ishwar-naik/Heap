import heapq

# arr =  [4, 3, 1, 29, 24, 22, 22, 6, 15, 2, 1]
# temp=arr
# Heap=[]
# for i in range(0,len(arr)):
#     temp=arr[:i+1]
#     heapq.heappush(Heap,temp)
    
# Answer=[]  #we dont need  minus here anyhow we needed in decresed order
# for lists in Heap:
#     heapq.heapify(lists)
#     if len(lists)%2!=0:
#         k=len(lists)//2
#         for i in range(0,k+1):
#             mid=heapq.heappop(lists)
#     else:
#         k=len(lists)//2
#         for i in range(0,k+1):
#             if i==k-1:
#                 first_index=heapq.heappop(lists)
#             else:
#                 second_index=heapq.heappop(lists)
#         mid=(first_index+second_index)//2
#     Answer.append(float(mid))
# print(Answer)
        
        


    



    





    
        
    
    
arr =  [4, 3, 1, 29, 24, 22, 22, 6, 15, 2, 1]
Heap=[]
for i in range(len(arr)):
    
    heapq.heappush(Heap,arr[i])
print(Heap)