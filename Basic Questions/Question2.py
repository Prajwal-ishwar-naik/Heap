import heapq
from collections import Counter
arr = [8, 9, 7, 10, 12, 13, 11, 6]

k = 4
word=""
Answer=[]
freq=Counter(arr)
print(freq)
final=[]
for key,value in freq.items():
    if len(Answer)<k:
        heapq.heappush(Answer,(value,key))
    elif Answer[0][0]< value:
        heapq.heappop(Answer)
        heapq.heappush(Answer,(value,key))
p=[num for count,num in Answer]
print(p[::-1])
# arr=[3, 1, 4, 4, 5, 2, 6, 1]
# k=2
# arr=sorted(arr,reverse=True)
# freq=Counter(arr)

# res=[]
# print(dict(freq))
# p=0
# answer=sorted(freq.items(),key=lambda x: x[1],reverse=True)
# for key,value in answer[:k]:
# 	res.append(key)
		        
# print(res)