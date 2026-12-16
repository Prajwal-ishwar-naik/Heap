# Heap

Heaps provide O(1) access to the root and O(log n) insertion/removal. They are useful when repeated operations require smallest or largest values efficiently.

## Core problem explanations

| Problem | Core logic |
|---|---|
| Basic Questions - question1 | Negate values to simulate a max heap, keep the five largest values, and return the minimum of that selected set. |
| Basic Questions - Question2 | Count frequencies and use heap priority to select the required frequent or ordered values efficiently. |
| Basic Questions - Question3 | Push `(frequency, character)` pairs into a heap and pop according to the required frequency and tie-breaking order. |
| Basic Questions - Question4 | Count word frequencies and use heap ordering to select or arrange the required words. |
| Basic Questions - Question5 | Build a heap over candidate values and repeatedly remove the next best root for the required ordering. |
| Basic Questions - Question6 | Push the head node of every linked list into a heap keyed by value, then pop the smallest and push that node's next. |
| Basic Questions - Question7 | Use heap ordering to combine two sorted arrays and select the first `k` valid pairs or elements. |
| Basic Questions - Question8 | Push the first element from every sorted row into a heap, then repeatedly pop and advance that row's next element. |
| Basic Questions - Question9 | Push all rope lengths into a min heap. Repeatedly combine the two smallest ropes and add the new cost until one remains. |
| Basic Questions - Question10 | Push file sizes into a heap and repeatedly merge the two smallest, adding each merge cost to the total. |
| Basic Questions - Question11 | Maintain heap ordering to process array products or boundary elements and find the required minimum/maximum result. |
| Bottom-up Heap Implementation | Copy the array, then call heapify downward for nodes from the last parent to the root. |
| Top-down Heap Implementation | Insert each value from the array through an upward sift or heap push operation. |
