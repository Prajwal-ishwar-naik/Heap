# import heapq
# s= "the devil in the sky"
# freq={}
# word=""
# Heap=[]
# for letter in s:
#     if letter==" ":
#         freq[word]=freq.get(word,0)+1
#         word=""
       
#     else:
#         word+=letter
# freq[word]=freq.get(word,0)+1
# print(freq)
# for key,value in freq.items():
#     heapq.heappush(Heap,(-value,(key,value)))
# print(Heap)
import heapq
from collections import Counter
words =["i","love","leetcode","i","love","coding"]

freq=Counter(words)
Heap=[]
k=3
for key,value in freq.items():
    
    if len(Heap)<k:
        heapq.heappush(Heap,(value,key))
    elif Heap[0][0]<value:
        heapq.heappop(Heap)
        heapq.heappush(Heap,(value,key))
p=[word for count,word in sorted(Heap,key=lambda x : x[0],reverse=True)]
print(p)