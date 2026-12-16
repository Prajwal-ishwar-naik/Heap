import heapq
nums=[10, 5, 4, 3, 48, 6, 2, 33, 53, 10]
q=[]
k=5
for num in nums:# here we want the smallest value right thats why we removed all largest value...we cant simply pop the largest we poped by using "-" sign which mkes largets number into smallest
    if len(q)<k:
        heapq.heappush(q,-num)
    elif -q[0]>num:# 
        heapq.heappop(q)
        heapq.heappush(q,-num)
print(-q[0])

