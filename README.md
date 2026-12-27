# DSA Viz

Step through data structure and algorithm solutions one line at a time.

Open `index.html` for the searchable home page. Every visualizer is one self-contained HTML file.

## Sorting

- [Sort an Array (Bubble Sort)](sorting/sort-an-array-bubble-sort/index.html): Swap neighbours that are out of order; each pass settles the largest value left.
- [Sort an Array (Insertion Sort)](sorting/sort-an-array-insertion-sort/index.html): Lift out one value, shift bigger ones right, and drop it in the gap.
- [Sort an Array (Merge Sort)](sorting/sort-an-array-merge-sort/index.html): Split down to single values, then merge sorted halves back together.
- [Sort an Array (Quick Sort)](sorting/sort-an-array-quick-sort/index.html): Sweep smaller values left of a pivot, then sort each side.
- [Sort an Array (Selection Sort)](sorting/sort-an-array-selection-sort/index.html): Find the smallest value left and swap it into the next place.

## Linked lists

- [Round Robin Scheduling](linked-lists/round-robin-time-slots/index.html): Processes sit in a circular linked list and take turns on the CPU.

## Stacks and queues

- [Design Circular Queue](stacks-queues/design-circular-queue/index.html): An array whose front and rear wrap around with modulo.
- [Implement Queue using Stacks](stacks-queues/implement-queue-using-stacks/index.html): Pouring one stack into another reverses it, so the oldest value lands on top.

## Recursion

- [Tower of Hanoi](recursion/tower-of-hanoi/index.html): Watch the recursive solution move the disks, one move at a time.
- [Tower of Hanoi with a Stack](recursion/tower-of-hanoi-explicit-stack/index.html): Replace recursion with a to-do stack of smaller moves.
- [Tower of Hanoi: The Recursion](recursion/tower-of-hanoi-recursion/index.html): The same puzzle, with the focus on the recursive calls.

## Trees

- [Closest Nodes Queries in a Binary Search Tree](trees/closest-nodes-queries-in-a-binary-search-tree/index.html): Find the nearest value at or below, and at or above, each query.
- [Count Nodes with a Sibling](trees/sibling-node-counter/index.html): Every node with two children adds 2 to the count on the way back up.
- [Delete Node in a BST](trees/delete-node-in-a-bst/index.html): Put the left child in the deleted spot and hang the right side under its largest node.
- [Lowest Common Ancestor of a Binary Search Tree](trees/lowest-common-ancestor-of-a-binary-search-tree/index.html): Walk down until the two targets fall on different sides.
- [Lowest Common Ancestor of a Binary Tree](trees/lowest-common-ancestor-of-a-binary-tree/index.html): The first node that hears back from both sides is the answer.
- [Three Traversals in One Pass](trees/one-pass-tree-traversals/index.html): Visit each node three times with one stack to get preorder, inorder and postorder.

## Graphs

- [Bellman-Ford](graphs/bellman-ford-walkthrough/index.html): Relax every edge again and again until the distances settle.
- [Bellman-Ford: Negative Cycles](graphs/bellman-ford-cycle-detector/index.html): If one extra pass still improves a distance, there is a negative cycle.
- [Dijkstra on a Small City](graphs/ecograph-dijkstra/index.html): Follow the distances, parents and heap as Dijkstra crosses a street map in C++.
- [Number of Ways to Arrive at Destination (the ways[] fix)](graphs/number-of-ways-to-arrive-at-destination-ways-array/index.html): Tight edges form an ordered graph, so counts can be added as Dijkstra runs.
- [Number of Ways to Arrive at Destination (why paths get lost)](graphs/number-of-ways-to-arrive-at-destination-lost-paths/index.html): See the moment a tie makes the simple version drop a shortest path.
- [Swim in Rising Water](graphs/swim-in-rising-water/index.html): Cells open as the water climbs; find the earliest time a path exists.

## Union find

- [Accounts Merge (account indexes as nodes)](union-find/accounts-merge-by-index/index.html): Account numbers are the nodes, and a repeated email joins two of them.
- [Accounts Merge (emails as nodes)](union-find/accounts-merge-by-email/index.html): Every email is a node, and a shared email links two accounts.
- [Redundant Connection](union-find/redundant-connection/index.html): Join edges one by one; the edge whose ends are already joined closes the cycle.

## Dynamic programming

- [Best Time to Buy and Sell Stock II](dynamic-programming/best-time-to-buy-and-sell-stock-ii/index.html): Seven solutions compared, from recursion with memo down to two numbers.
- [Count Square Submatrices with All Ones](dynamic-programming/count-square-submatrices-with-all-ones/index.html): Each cell asks how big a square of 1s can start there; the answers add up to the count.
- [Maximal Square](dynamic-programming/maximal-square/index.html): The biggest all-1s square starting at a cell depends on its three neighbours.

## Bits and number theory

- [Number of Subarrays With Bitwise AND Equal to GCD I](bit-manipulation/number-of-subarrays-with-bitwise-and-equal-to-gcd-i/index.html): Group runs that share the same GCD and AND, and carry only the groups forward.

## Adding one

```
python3 tools/site.py add page.html --topic graphs --slug my-problem \
  --title "My Problem" --idea "One plain sentence."
```

`index.html` and this file are generated from `catalog.json`; do not edit them by hand.
