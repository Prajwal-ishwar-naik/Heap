import heapq
from collections import Counter
s="tree"
freq=Counter(s)
print(dict(freq))
ans=""
answer=[]
for key,value in freq.items():
    heapq.heappush(answer,(value,key))
while answer:
    count,letter=heapq.heappop(answer)
    how_many_bro=count*letter
    ans+=how_many_bro
print(ans)
