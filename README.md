# DSA Viz

Step through data structure and algorithm solutions one line at a time.

**Open the site: https://space-fighter.github.io/DSA-VIZUALIZER/**

100 visualizers, grouped like my notes and searchable by problem, topic or technique.

## Arrays

### Arrays

- [Two Sum](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/two-sum/): Remember every number seen so far, and look up the one that completes the target.
- [Concatenation of Array](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/concatenation-of-array/): Build an answer twice as long, where the second half repeats the first.
- [Contains Duplicate](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/contains-duplicate/): Keep a set of what has been seen; the first repeat gives the answer.
- [Valid Anagram](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/valid-anagram/): Count letters up for one word and down for the other; every count must end at zero.
- [Group Anagrams](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/group-anagrams/): Words with the same letter counts share one key, so a dict groups them.
- [Top K Frequent Elements](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/top-k-frequent-elements/): Put each number in a bucket named after its count, then read the buckets from the top.
- [Encode and Decode Strings](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/encode-and-decode-strings/): Write each word's length and a # before it, so decoding always knows how far to read.
- [Product of Array Except Self](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/product-of-array-except-self/): The answer at i is everything on its left times everything on its right.
- [Subarray Sum Equals K](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/subarray-sum-equals-k/): A subarray sums to k when two running totals differ by k, so count earlier totals in a dict.
- [Valid Sudoku](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/valid-sudoku/): Keep one set per row, column and 3 by 3 square, and look for a digit that is already there.
- [Longest Consecutive Sequence](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/longest-consecutive-sequence/): Only start counting at a number that has no left neighbour.

### Kadane's algorithm

- [Maximum Subarray](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/maximum-subarray/): At each number, either extend the running sum or start again here.
- [Maximum Sum Circular Subarray](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/maximum-sum-circular-subarray/): A subarray that wraps around is the total minus a middle piece, so remove the smallest middle.

### Sliding window

#### Fixed window

- [Contains Duplicate II](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/contains-duplicate-ii/): Keep only the last k numbers in a set, and check each new number against it.
- [Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/): Slide a window of size k and compare its sum with k times the threshold.

#### Variable window

- [Minimum Size Subarray Sum](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/minimum-size-subarray-sum/): Grow the window until the sum is big enough, then shrink it while it still is.
- [Longest Substring Without Repeating Characters](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/longest-substring-without-repeating-characters/): When a letter repeats, drop letters from the left until the old copy is gone.
- [Longest Repeating Character Replacement](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/longest-repeating-character-replacement/): A window works if the letters that are not the most common one number at most k.
- [Longest Turbulent Subarray](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/longest-turbulent-subarray/): Compare neighbours; restart the window when the sign repeats or the numbers are equal.

<br>

- [Best Time to Buy and Sell Stock](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/best-time-to-buy-and-sell-stock/): Hold the cheapest day so far, and try to sell on every later day.
- [Permutation in String](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/permutation-in-string/): Slide a window as long as s1 over s2 and compare the letter counts.
- [Minimum Window Substring](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/minimum-window-substring/): Grow until every needed letter is inside, then shrink as far as possible.
- [Sliding Window Maximum](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/sliding-window-maximum/): Keep a queue of indices whose values only fall, so the front is always the maximum.

### Two pointers

- [Valid Palindrome](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/valid-palindrome/): Walk in from both ends, skip what is not a letter or digit, and compare.
- [Two Sum II - Input Array Is Sorted](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/two-sum-ii-input-array-is-sorted/): Too small? Move the left pointer. Too big? Move the right one.
- [3Sum](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/3sum/): Sort, fix one number, then find the other two with pointers from both ends.
- [Remove Duplicates from Sorted Array](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/remove-duplicates-from-sorted-array/): One pointer reads every number, the other marks where the next new one goes.
- [Remove Duplicates from Sorted Array II](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/remove-duplicates-from-sorted-array-ii/): A number may stay unless it equals the one two places back in the kept part.
- [Container With Most Water](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/container-with-most-water/): Start as wide as possible, and always move the shorter line.
- [Trapping Rain Water](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/trapping-rain-water/): The lower side decides the water level, so always settle that side first.

### Prefix sum

#### Basic 1D prefix sum

- [Range Sum Query - Immutable](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/range-sum-query-immutable/): Store running totals once, then every range sum is one subtraction.

#### Prefix sum + hashmap

- [Subarray Sum Equals K](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/subarray-sum-equals-k/): A subarray sums to k when two running totals differ by k, so count earlier totals in a dict.
- [Longest Subarray with Sum K](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/longest-subarray-with-sum-k/): Remember where each running total first appeared, so the subarray is as long as possible.

#### Pivot

- [Find Pivot Index](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/find-pivot-index/): Know the total and the left sum, and the right sum follows.

#### Range sum 2D

- [Range Sum Query 2D - Immutable](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/range-sum-query-2d-immutable/): Store the sum of every corner rectangle, then combine four of them.

<br>

### LeetCode contests

#### Two pointers

- [Count Frequency Staircase Subarrays](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/count-frequency-staircase-subarray/): Fix the left end, grow to the right, and keep count of how many values have the right frequency.
- [Number of Subarrays With Bitwise AND Equal to GCD I](https://space-fighter.github.io/DSA-VIZUALIZER/bit-manipulation/number-of-subarrays-with-bitwise-and-equal-to-gcd-i/): Group subarrays that share the same GCD and AND, and carry only the groups forward.

## Hashing

- [Longest Consecutive Sequence](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/longest-consecutive-sequence/): Only start counting at a number that has no left neighbour.

## Stacks and queues

### Stacks

- [Baseball Game](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/baseball-game/): Keep the scores on a stack; every operation only touches the top.
- [Valid Parentheses](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/valid-parentheses/): Every closing bracket must match the newest one still open.
- [Min Stack](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/min-stack/): A second stack remembers the minimum at every height of the first one.
- [Evaluate Reverse Polish Notation](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/evaluate-reverse-polish-notation/): Numbers wait on a stack; an operator takes the top two and puts back the result.
- [Daily Temperatures](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/daily-temperatures/): Days wait on a stack until a warmer day comes and answers them.
- [Car Fleet](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/car-fleet/): From the front car backward, a car that would arrive sooner joins the fleet ahead.
- [Largest Rectangle in Histogram](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/largest-rectangle-in-histogram/): A bar can stretch right until a lower bar comes; the stack finds that moment.

## Binary search

- [Binary Search](https://space-fighter.github.io/DSA-VIZUALIZER/searching/binary-search/): Look at the middle and throw away the half that cannot hold the target.
- [Search a 2D Matrix](https://space-fighter.github.io/DSA-VIZUALIZER/searching/search-a-2d-matrix/): Read the matrix as one long sorted list and binary search that.
- [Guess Number Higher or Lower](https://space-fighter.github.io/DSA-VIZUALIZER/searching/guess-number-higher-or-lower/): Always guess the middle of what is still possible.
- [Koko Eating Bananas](https://space-fighter.github.io/DSA-VIZUALIZER/searching/koko-eating-bananas/): Binary search the eating speed: if a speed works, every faster one works too.
- [Find Minimum in Rotated Sorted Array](https://space-fighter.github.io/DSA-VIZUALIZER/searching/find-minimum-in-rotated-sorted-array/): Compare the middle with the smallest known number on the right to see which side holds the minimum.
- [Search in Rotated Sorted Array](https://space-fighter.github.io/DSA-VIZUALIZER/searching/search-in-rotated-sorted-array/): One half around the middle is always sorted, and a sorted half is easy to check.
- [Time Based Key-Value Store](https://space-fighter.github.io/DSA-VIZUALIZER/searching/time-based-key-value-store/): Each key has a list sorted by time, so a lookup is a binary search.
- [Median of Two Sorted Arrays](https://space-fighter.github.io/DSA-VIZUALIZER/searching/median-of-two-sorted-arrays/): Cut both arrays so the left parts hold half of all numbers, and move the cut by binary search.

## Linked lists

### Implementation of linked list

- [Design Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/design-linked-list/): A dummy node in front means every insert and delete works the same way.
- [LRU Cache](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/lru-cache/): A dict finds the node, and a doubly linked list keeps the order of use.

#### Doubly linked list

- [Design Browser History](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/design-browser-history/): Pages form a doubly linked list, and one pointer is the page you are on.

### Merging concept

- [Merge Two Sorted Lists](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/merge-two-sorted-lists/): Take the smaller front node each time, then attach what is left.
- [Merge k Sorted Lists](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/merge-k-sorted-lists/): Merge in pairs, or let a heap always hand out the smallest front node.

### Reversing linked list concept

- [Reverse Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/reverse-linked-list/): Turn each arrow around, keeping hold of the rest of the list.
- [Reverse Nodes in k-Group](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/reverse-nodes-in-k-group/): Find the k-th node, reverse that piece, and hook it back in.

### Pointers with a gap

- [Remove Nth Node From End of List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/remove-nth-node-from-end-of-list/): Keep two pointers n nodes apart; when the front one ends, the back one is in place.

### Fast and slow pointers

- [Middle of the Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/middle-of-the-linked-list/): One pointer goes twice as fast; when it ends, the other is in the middle.
- [Maximum Twin Sum of a Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/maximum-twin-sum-of-a-linked-list/): Reverse the second half, then walk both halves together.
- [Linked List Cycle](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/linked-list-cycle/): On a loop, a faster runner always catches a slower one.
- [Linked List Cycle II](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/linked-list-cycle-ii/): After the two pointers meet, a new walk from the head meets the other at the start of the cycle.
- [Find the Duplicate Number](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/find-the-duplicate-number/): Read each number as an arrow to an index; the repeated number is where the loop begins.
- [Reorder List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/reorder-list/): Cut in the middle, reverse the second half, and weave the two together.

<br>

- [Palindrome Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/palindrome-linked-list/): Reverse the second half and compare it with the first.

<br>

### More linked lists

- [Copy List with Random Pointer](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/copy-list-with-random-pointer/): Copy the nodes first, remember which copy belongs to which node, then set the random arrows.
- [Add Two Numbers](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/add-two-numbers/): Add digit by digit from the front and carry the 1, as on paper.
- [Remove Duplicates from Sorted List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/remove-duplicates-from-sorted-list/): While the next node has the same value, jump over it.
- [Delete Node in a Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/delete-node-in-a-linked-list/): Copy the next value into this node, then delete the next node instead.

## Trees

### Traversals

- [Three Traversals in One Pass](https://space-fighter.github.io/DSA-VIZUALIZER/trees/one-pass-tree-traversals/): Visit each node three times with one stack to get preorder, inorder and postorder.

<br>

### DFS

#### Lowest common ancestor

- [Lowest Common Ancestor of a Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-tree/): The first node that hears back from both sides is the answer.
- [Lowest Common Ancestor of a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-search-tree/): Walk down until the two targets fall on different sides.

## Binary trees and binary search trees

- [Three Traversals in One Pass](https://space-fighter.github.io/DSA-VIZUALIZER/trees/one-pass-tree-traversals/): Visit each node three times with one stack to get preorder, inorder and postorder.

<br>

- [Closest Nodes Queries in a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/closest-nodes-queries-in-a-binary-search-tree/): Find the nearest value at or below, and at or above, each query.

<br>

- [Delete Node in a BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/delete-node-in-a-bst/): Put the left child in the deleted spot and hang the right side under its largest node.

<br>

- [Lowest Common Ancestor of a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-search-tree/): Walk down until the two targets fall on different sides.

## Greedy

- [Maximum Subarray](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/maximum-subarray/): At each number, either extend the running sum or start again here.

## Graphs

### Shortest path algorithms

- [Dijkstra on a Small City](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/ecograph-dijkstra/): Follow the distances, parents and heap as Dijkstra crosses a street map in C++.
- [Bellman-Ford](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/bellman-ford-walkthrough/): Relax every edge again and again until the distances settle.
- [Bellman-Ford: Negative Cycles](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/bellman-ford-cycle-detector/): If one extra pass still improves a distance, there is a negative cycle.

<br>

- [Swim in Rising Water](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/swim-in-rising-water/): Cells open as the water climbs; find the earliest time a path exists.

<br>

- [Number of Ways to Arrive at Destination (the ways[] fix)](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-ways-to-arrive-at-destination-ways-array/): Tight edges form an ordered graph, so counts can be added as Dijkstra runs.
- [Number of Ways to Arrive at Destination (why paths get lost)](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-ways-to-arrive-at-destination-lost-paths/): See the moment a tie makes the simple version drop a shortest path.

<br>

### Minimum spanning tree

#### Disjoint set and union

- [Redundant Connection](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/redundant-connection/): Join edges one by one; the edge whose ends are already joined closes the cycle.
- [Accounts Merge (emails as nodes)](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/accounts-merge-by-email/): Every email is a node, and a shared email links two accounts.
- [Accounts Merge (account indexes as nodes)](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/accounts-merge-by-index/): Account numbers are the nodes, and a repeated email joins two of them.
- [Longest Consecutive Sequence](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/longest-consecutive-sequence/): Only start counting at a number that has no left neighbour.

## Dynamic programming

### Grids

- [Unique Paths II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/unique-paths-ii/): Paths from a cell are the paths going down plus the paths going right; an obstacle gives 0.

<br>

- [Maximal Square](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/maximal-square/): The biggest all-1s square starting at a cell depends on its three neighbours.
- [Count Square Submatrices with All Ones](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/count-square-submatrices-with-all-ones/): Each cell asks how big a square of 1s can start there; the answers add up to the count.

### Stocks questions

- [Best Time to Buy and Sell Stock](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/best-time-to-buy-and-sell-stock/): Hold the cheapest day so far, and try to sell on every later day.
- [Best Time to Buy and Sell Stock II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/best-time-to-buy-and-sell-stock-ii/): Eight solutions compared, from recursion with memo down to a one-pass greedy.

## More visualizers

### Sorting

- [Sort an Array (Bubble Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-bubble-sort/): Swap neighbours that are out of order; each pass settles the largest value left.
- [Sort an Array (Insertion Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-insertion-sort/): Lift out one value, shift bigger ones right, and drop it in the gap.
- [Sort an Array (Merge Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-merge-sort/): Split down to single values, then merge sorted halves back together.
- [Sort an Array (Quick Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-quick-sort/): Sweep smaller values left of a pivot, then sort each side.
- [Sort an Array (Selection Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-selection-sort/): Find the smallest value left and swap it into the next place.

### Linked lists

- [Round Robin Scheduling](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/round-robin-time-slots/): Processes sit in a circular linked list and take turns on the CPU.

### Stacks and queues

- [Design Circular Queue](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/design-circular-queue/): An array whose front and rear wrap around with modulo.
- [Implement Queue using Stacks](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/implement-queue-using-stacks/): Pouring one stack into another reverses it, so the oldest value lands on top.

### Recursion

- [Tower of Hanoi](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi/): Watch the recursive solution move the disks, one move at a time.
- [Tower of Hanoi with a Stack](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi-explicit-stack/): Replace recursion with a to-do stack of smaller moves.
- [Tower of Hanoi: The Recursion](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi-recursion/): The same puzzle, with the focus on the recursive calls.

### Trees

- [Count Nodes with a Sibling](https://space-fighter.github.io/DSA-VIZUALIZER/trees/sibling-node-counter/): Every node with two children adds 2 to the count on the way back up.

## Adding one

```
python3 tools/site.py add page.html --topic graphs --slug my-problem \
  --title "My Problem" --idea "One plain sentence."
```

Then put its slug in `tools/notes.txt`, under the group it belongs to, and run `python3 tools/site.py build`.

## The skill

[`skills/dsa-code-stepper/SKILL.md`](skills/dsa-code-stepper/SKILL.md) holds the full instructions for making these pages. Give it to any AI coding agent to build a new visualizer in the same style.

`index.html` and this file are generated from `catalog.json` and `tools/notes.txt`; do not edit them by hand.
