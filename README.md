# DSA Viz

Step through data structure and algorithm solutions one line at a time.

**Open the site: https://space-fighter.github.io/DSA-VIZUALIZER/**

31 visualizers, searchable by problem, topic or technique.

## Sorting

- [Sort an Array (Bubble Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-bubble-sort/): Swap neighbours that are out of order; each pass settles the largest value left.
- [Sort an Array (Insertion Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-insertion-sort/): Lift out one value, shift bigger ones right, and drop it in the gap.
- [Sort an Array (Merge Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-merge-sort/): Split down to single values, then merge sorted halves back together.
- [Sort an Array (Quick Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-quick-sort/): Sweep smaller values left of a pivot, then sort each side.
- [Sort an Array (Selection Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-selection-sort/): Find the smallest value left and swap it into the next place.

## Linked lists

- [Round Robin Scheduling](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/round-robin-time-slots/): Processes sit in a circular linked list and take turns on the CPU.

## Stacks and queues

- [Design Circular Queue](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/design-circular-queue/): An array whose front and rear wrap around with modulo.
- [Implement Queue using Stacks](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/implement-queue-using-stacks/): Pouring one stack into another reverses it, so the oldest value lands on top.

## Recursion

- [Tower of Hanoi](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi/): Watch the recursive solution move the disks, one move at a time.
- [Tower of Hanoi with a Stack](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi-explicit-stack/): Replace recursion with a to-do stack of smaller moves.
- [Tower of Hanoi: The Recursion](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi-recursion/): The same puzzle, with the focus on the recursive calls.

## Trees

- [Closest Nodes Queries in a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/closest-nodes-queries-in-a-binary-search-tree/): Find the nearest value at or below, and at or above, each query.
- [Count Nodes with a Sibling](https://space-fighter.github.io/DSA-VIZUALIZER/trees/sibling-node-counter/): Every node with two children adds 2 to the count on the way back up.
- [Delete Node in a BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/delete-node-in-a-bst/): Put the left child in the deleted spot and hang the right side under its largest node.
- [Lowest Common Ancestor of a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-search-tree/): Walk down until the two targets fall on different sides.
- [Lowest Common Ancestor of a Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-tree/): The first node that hears back from both sides is the answer.
- [Three Traversals in One Pass](https://space-fighter.github.io/DSA-VIZUALIZER/trees/one-pass-tree-traversals/): Visit each node three times with one stack to get preorder, inorder and postorder.

## Graphs

- [Bellman-Ford](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/bellman-ford-walkthrough/): Relax every edge again and again until the distances settle.
- [Bellman-Ford: Negative Cycles](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/bellman-ford-cycle-detector/): If one extra pass still improves a distance, there is a negative cycle.
- [Dijkstra on a Small City](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/ecograph-dijkstra/): Follow the distances, parents and heap as Dijkstra crosses a street map in C++.
- [Number of Ways to Arrive at Destination (the ways[] fix)](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-ways-to-arrive-at-destination-ways-array/): Tight edges form an ordered graph, so counts can be added as Dijkstra runs.
- [Number of Ways to Arrive at Destination (why paths get lost)](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-ways-to-arrive-at-destination-lost-paths/): See the moment a tie makes the simple version drop a shortest path.
- [Swim in Rising Water](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/swim-in-rising-water/): Cells open as the water climbs; find the earliest time a path exists.

## Union find

- [Accounts Merge (account indexes as nodes)](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/accounts-merge-by-index/): Account numbers are the nodes, and a repeated email joins two of them.
- [Accounts Merge (emails as nodes)](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/accounts-merge-by-email/): Every email is a node, and a shared email links two accounts.
- [Redundant Connection](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/redundant-connection/): Join edges one by one; the edge whose ends are already joined closes the cycle.

## Dynamic programming

- [Best Time to Buy and Sell Stock II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/best-time-to-buy-and-sell-stock-ii/): Eight solutions compared, from recursion with memo down to a one-pass greedy.
- [Count Square Submatrices with All Ones](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/count-square-submatrices-with-all-ones/): Each cell asks how big a square of 1s can start there; the answers add up to the count.
- [Maximal Square](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/maximal-square/): The biggest all-1s square starting at a cell depends on its three neighbours.
- [Unique Paths II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/unique-paths-ii/): Paths from a cell are the paths going down plus the paths going right; an obstacle gives 0.

## Bits and number theory

- [Number of Subarrays With Bitwise AND Equal to GCD I](https://space-fighter.github.io/DSA-VIZUALIZER/bit-manipulation/number-of-subarrays-with-bitwise-and-equal-to-gcd-i/): Group subarrays that share the same GCD and AND, and carry only the groups forward.

## Adding one

```
python3 tools/site.py add page.html --topic graphs --slug my-problem \
  --title "My Problem" --idea "One plain sentence."
```

## The skill

[`skills/dsa-code-stepper/SKILL.md`](skills/dsa-code-stepper/SKILL.md) holds the full instructions for making these pages. Give it to any AI coding agent to build a new visualizer in the same style.

`index.html` and this file are generated from `catalog.json`; do not edit them by hand.
