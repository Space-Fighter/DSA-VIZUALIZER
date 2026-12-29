# DSA Viz

Step through data structure and algorithm solutions one line at a time.

**Open the site: https://space-fighter.github.io/DSA-VIZUALIZER/**

231 visualizers, grouped like my notes and searchable by problem, topic or technique.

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

## Sorting

- [Sort an Array (Bubble Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-bubble-sort/): Swap neighbours that are out of order; each pass settles the largest value left.
- [Sort an Array (Selection Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-selection-sort/): Find the smallest value left and swap it into the next place.
- [Sort an Array (Insertion Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-insertion-sort/): Lift out one value, shift bigger ones right, and drop it in the gap.

<br>

- [Sort an Array (Merge Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-merge-sort/): Split down to single values, then merge sorted halves back together.
- [Sort an Array (Quick Sort)](https://space-fighter.github.io/DSA-VIZUALIZER/sorting/sort-an-array-quick-sort/): Sweep smaller values left of a pivot, then sort each side.

## Stacks and queues

### Stacks

- [Baseball Game](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/baseball-game/): Keep the scores on a stack; every operation only touches the top.
- [Valid Parentheses](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/valid-parentheses/): Every closing bracket must match the newest one still open.
- [Min Stack](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/min-stack/): A second stack remembers the minimum at every height of the first one.
- [Evaluate Reverse Polish Notation](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/evaluate-reverse-polish-notation/): Numbers wait on a stack; an operator takes the top two and puts back the result.
- [Daily Temperatures](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/daily-temperatures/): Days wait on a stack until a warmer day comes and answers them.
- [Car Fleet](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/car-fleet/): From the front car backward, a car that would arrive sooner joins the fleet ahead.
- [Largest Rectangle in Histogram](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/largest-rectangle-in-histogram/): A bar can stretch right until a lower bar comes; the stack finds that moment.

### Queues

- [Implement Queue using Stacks](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/implement-queue-using-stacks/): Pouring one stack into another turns the order around.
- [Design Circular Queue](https://space-fighter.github.io/DSA-VIZUALIZER/stacks-queues/design-circular-queue/): After the last place comes the first one again, so freed places are used anew.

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

#### Circular linked list

- [Round Robin Scheduling](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/round-robin-time-slots/): Processes sit in a circular linked list and take turns on the CPU.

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

- [Middle of the Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/middle-of-the-linked-list/): One pointer goes twice as fast; when it ends, the other is in the middle.
- [Reverse Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/reverse-linked-list/): Turn each arrow around, keeping hold of the rest of the list.
- [Palindrome Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/palindrome-linked-list/): Reverse the second half and compare it with the first.

<br>

- [Copy List with Random Pointer](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/copy-list-with-random-pointer/): Copy the nodes first, remember which copy belongs to which node, then set the random arrows.
- [Add Two Numbers](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/add-two-numbers/): Add digit by digit from the front and carry the 1, as on paper.
- [Remove Duplicates from Sorted List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/remove-duplicates-from-sorted-list/): While the next node has the same value, jump over it.
- [Delete Node in a Linked List](https://space-fighter.github.io/DSA-VIZUALIZER/linked-lists/delete-node-in-a-linked-list/): Copy the next value into this node, then delete the next node instead.

## Trees

### Traversals

- [Binary Tree Preorder Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-preorder-traversal/): Write the node first, then everything on its left, then everything on its right.
- [Binary Tree Inorder Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-inorder-traversal/): Finish the whole left side, write the node, then do the right side.
- [Binary Tree Postorder Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-postorder-traversal/): Finish both sides first and write the node last.

<br>

- [Preorder, Inorder and Postorder in One Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/one-pass-tree-traversals/): Every node is passed three times; each time belongs to one of the three orders.

<br>

- [Binary Tree Level Order Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-level-order-traversal/): A queue hands out the nodes level by level; its size tells where a level ends.

### BFS

#### Basic BFS

- [Binary Tree Right Side View](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-right-side-view/): Go level by level and keep the last node of each level.

### Morris traversal

- [Morris Inorder Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/morris-inorder-traversal/): Borrow empty right arrows as a way back up, so no stack is needed.

<br>

### Tries

- [Implement Trie (Prefix Tree)](https://space-fighter.github.io/DSA-VIZUALIZER/trees/implement-trie-prefix-tree/): Words that start the same share the same path of letters.
- [Design Add and Search Words Data Structure](https://space-fighter.github.io/DSA-VIZUALIZER/trees/design-add-and-search-words-data-structure/): A trie, where a dot in the search tries every child.
- [Word Search](https://space-fighter.github.io/DSA-VIZUALIZER/trees/word-search/): Follow the word from cell to cell, and undo a step when it leads nowhere.
- [Word Search II](https://space-fighter.github.io/DSA-VIZUALIZER/trees/word-search-ii/): Put all words in a trie, then walk the board and the trie together.

### DFS

#### Comparing two trees

- [Same Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/same-tree/): Two trees are equal if the roots match and both pairs of subtrees match.
- [Subtree of Another Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/subtree-of-another-tree/): At every node with the right value, ask: is this the same tree?

#### Depth of binary tree

- [Maximum Depth of Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/maximum-depth-of-binary-tree/): The depth of a tree is 1 plus the deeper of its two sides.
- [Diameter of Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/diameter-of-binary-tree/): The longest path through a node is its left height plus its right height.
- [Balanced Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/balanced-binary-tree/): Compute heights from the bottom and compare both sides at every node.

#### Lowest common ancestor

- [Lowest Common Ancestor of a Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-tree/): The first node that hears back from both sides is the answer.
- [Lowest Common Ancestor of a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-search-tree/): Walk down until the two targets fall on different sides.

#### Count good nodes

- [Count Good Nodes in Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/count-good-nodes-in-binary-tree/): Carry the largest value on the path; a node that is not smaller is good.

#### Counting siblings

- [Count Nodes with a Sibling](https://space-fighter.github.io/DSA-VIZUALIZER/trees/sibling-node-counter/): Every node with two children adds 2 to the count on the way back up.

#### Building trees

- [Construct Binary Tree from Preorder and Inorder Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/construct-binary-tree-from-preorder-and-inorder-traversal/): Preorder names the root, and inorder shows what is left and right of it.

#### Maximum path sum

- [Binary Tree Maximum Path Sum](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-maximum-path-sum/): Each node returns its best one-sided path, and records the best path that bends at it.

#### BST

- [Validate Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/validate-binary-search-tree/): Every node must lie between two limits that get tighter on the way down.
- [Search in a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/search-in-a-binary-search-tree/): Compare once at each node and go to the only side that can hold the value.

##### Inorder traversal of a BST is sorted

- [Kth Smallest Element in a BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/kth-smallest-element-in-a-bst/): Inorder visits a search tree in sorted order, so stop at the k-th node.
- [Kth Largest Element in BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/kth-largest-element-in-bst/): Walk right, node, left: that visits a search tree from large to small.
- [Minimum Distance Between BST Nodes](https://space-fighter.github.io/DSA-VIZUALIZER/trees/minimum-distance-between-bst-nodes/): Write the values in sorted order; the closest two are neighbours.
- [Lowest Common Ancestor of a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-search-tree/): Walk down until the two targets fall on different sides.

#### Serialize and deserialize

- [Serialize and Deserialize Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/serialize-and-deserialize-binary-tree/): Write the tree in preorder with a mark for every empty place, and read it back the same way.

## Binary trees and binary search trees

- [Binary Tree Preorder Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-preorder-traversal/): Write the node first, then everything on its left, then everything on its right.
- [Binary Tree Inorder Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-inorder-traversal/): Finish the whole left side, write the node, then do the right side.
- [Binary Tree Postorder Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-postorder-traversal/): Finish both sides first and write the node last.
- [Binary Tree Level Order Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-level-order-traversal/): A queue hands out the nodes level by level; its size tells where a level ends.
- [Preorder, Inorder and Postorder in One Traversal](https://space-fighter.github.io/DSA-VIZUALIZER/trees/one-pass-tree-traversals/): Every node is passed three times; each time belongs to one of the three orders.
- [Same Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/same-tree/): Two trees are equal if the roots match and both pairs of subtrees match.

<br>

- [Height of a Node in a Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/height-of-a-node-in-a-binary-tree/): Go down to the leaves first, then count the edges on the way back up.
- [Depth of a Node in a Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/depth-of-a-node-in-a-binary-tree/): Carry the distance from the root along with each node.
- [Balanced Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/balanced-binary-tree/): Compute heights from the bottom and compare both sides at every node.
- [Diameter of Binary Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/diameter-of-binary-tree/): The longest path through a node is its left height plus its right height.
- [Binary Tree Maximum Path Sum](https://space-fighter.github.io/DSA-VIZUALIZER/trees/binary-tree-maximum-path-sum/): Each node returns its best one-sided path, and records the best path that bends at it.

<br>

- [Validate Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/validate-binary-search-tree/): Every node must lie between two limits that get tighter on the way down.
- [Search in a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/search-in-a-binary-search-tree/): Compare once at each node and go to the only side that can hold the value.

<br>

- [Max Value in BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/max-value-in-bst/): Keep going right; the last node is the largest.
- [Min Value in BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/min-value-in-bst/): Keep going left; the last node is the smallest.
- [Floor in BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/floor-in-bst/): Every node that is small enough is a candidate; then try for a larger one on its right.
- [Ceil in BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/ceil-in-bst/): Every node that is large enough is a candidate; then try for a smaller one on its left.
- [Closest Nodes Queries in a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/closest-nodes-queries-in-a-binary-search-tree/): Write the tree as a sorted list once, then answer each query with a binary search.
- [Kth Smallest Element in a BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/kth-smallest-element-in-a-bst/): Inorder visits a search tree in sorted order, so stop at the k-th node.

<br>

- [Insert into a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/insert-into-a-binary-search-tree/): Walk down as if searching; the empty place you reach is where the value goes.
- [Delete Node in a BST](https://space-fighter.github.io/DSA-VIZUALIZER/trees/delete-node-in-a-bst/): Put the left child in the deleted spot and hang the right side under its largest node.

<br>

- [Lowest Common Ancestor of a Binary Search Tree](https://space-fighter.github.io/DSA-VIZUALIZER/trees/lowest-common-ancestor-of-a-binary-search-tree/): Walk down until the two targets fall on different sides.

## Heap and priority queues

- [Heap Implementation](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/heap-implementation/): A tree stored in an array, where a wrong value is fixed by swapping along one path.
- [Check if an Array Is a Min Heap](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/check-if-an-array-is-a-min-heap/): Compare every parent with its children; the leaves need no check.
- [Convert Min Heap to Max Heap](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/convert-min-heap-to-max-heap/): Forget the old order and repair every parent, from the last one up to the root.

<br>

- [Kth Largest Element in a Stream](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/kth-largest-element-in-a-stream/): Keep only the k largest values in a min heap; its top is the answer.
- [Last Stone Weight](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/last-stone-weight/): A max heap always hands out the two heaviest stones.
- [K Closest Points to Origin](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/k-closest-points-to-origin/): Keep k points in a max heap and throw out the farthest one each time.
- [Kth Largest Element in an Array](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/kth-largest-element-in-an-array/): Throw out the smallest value until only k are left.
- [Task Scheduler](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/task-scheduler/): Always run the task with the most copies left, and let it cool down in a queue.
- [Design Twitter](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/design-twitter/): Each user has a list in time order, so the feed is a merge of sorted lists.
- [Find Median from Data Stream](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/find-median-from-data-stream/): One heap for the smaller half and one for the larger half; the median is at their tops.

<br>

### LeetCode contests

- [Maximize Sum After At Most K Digit Rearrangements](https://space-fighter.github.io/DSA-VIZUALIZER/heaps/maximize-sum-after-at-most-k-digit-rearrangements/): Work out how much each number can gain, then take the k largest gains.

## Greedy

- [Assign Cookies](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/assign-cookies/): Give the smallest cookie that works to the least greedy child.
- [Maximum Subarray](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/maximum-subarray/): At each number, either extend the running sum or start again here.
- [Jump Game](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/jump-game/): Keep the farthest index you can reach; if you stand beyond it, you are stuck.
- [Jump Game II](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/jump-game-ii/): Treat the indices as levels: everything reachable in one more jump is the next level.
- [Gas Station](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/gas-station/): When the tank goes below zero, none of the stations so far can be the start.
- [Hand of Straights](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/hand-of-straights/): The smallest card left must start a group, so always begin there.
- [Merge Triplets to Form Target Triplet](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/merge-triplets-to-form-target-triplet/): Skip every triplet that is too big somewhere, and see if the rest cover all three numbers.
- [Partition Labels](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/partition-labels/): A part must reach the last place of every letter in it.
- [Valid Parenthesis String](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/valid-parenthesis-string/): Track the smallest and the largest number of brackets that could still be open.

<br>

### Intervals

- [Meeting Rooms](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/meeting-rooms/): Sort the meetings by start; only neighbours can overlap first.
- [Meeting Rooms II](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/meeting-rooms-ii/): Walk through all starts and ends in time order and count the meetings running at once.
- [Insert Interval](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/insert-interval/): Each interval is before the new one, after it, or gets swallowed by it.
- [Merge Intervals](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/merge-intervals/): Sort by start; each interval either extends the last one or starts a new one.
- [Non-overlapping Intervals](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/non-overlapping-intervals/): When two intervals overlap, remove the one that ends later.
- [Minimum Interval to Include Each Query](https://space-fighter.github.io/DSA-VIZUALIZER/greedy/minimum-interval-to-include-each-query/): Answer the queries from small to large and keep the open intervals in a heap, shortest on top.

## Recursion

- [Tower of Hanoi](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi/): Move the smaller tower out of the way, move the largest disk, move the smaller tower on top.
- [Tower of Hanoi: The Recursion](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi-recursion/): The same puzzle with real rods: watch which call moves which disk.
- [Tower of Hanoi with a Stack](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/tower-of-hanoi-explicit-stack/): Replace the recursion with a to-do stack; each task remembers how far it is.

## Backtracking

### Subsets

- [Subsets](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/subsets/): For each number there are two choices: take it or leave it.
- [Subsets II](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/subsets-ii/): Sort, and on one level never start twice with the same value.

### Combinations

- [Combinations](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/combinations/): Always pick a larger number than the last one, so each group is built once.
- [Combination Sum](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/combination-sum/): After choosing a number you may choose it again, but never go back to an earlier one.
- [Combination Sum II](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/combination-sum-ii/): Each number once, and on one level never start twice with the same value.
- [Letter Combinations of a Phone Number](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/letter-combinations-of-a-phone-number/): One level per digit, one branch per letter on that key.

### Permutations

- [Permutations](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/permutations/): At each place try every number that is not used yet.
- [Permutations II](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/permutations-ii/): At one place, never put the same value twice.
- [Generate Parentheses](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/generate-parentheses/): Only add a bracket that keeps the string valid, so every finished string counts.
- [Palindrome Partitioning](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/palindrome-partitioning/): Cut off a palindrome at the front, then solve the rest.
- [N-Queens](https://space-fighter.github.io/DSA-VIZUALIZER/recursion/n-queens/): One queen per row; try each column that no earlier queen attacks.

## Graphs

### Adjacency list

- [Clone Graph](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/clone-graph/): Remember the copy of each node, so every node is copied once and loops do no harm.

### Cycles

#### Undirected graph

- [Detect Cycle in an Undirected Graph](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/detect-cycle-in-an-undirected-graph/): Walk through the graph; a visited neighbour that is not where you came from closes a loop.

#### Directed graph

##### Topo sort

- [Course Schedule](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/course-schedule/): All courses can be taken exactly when the graph of needs has no cycle.
- [Course Schedule II](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/course-schedule-ii/): Always take a course that needs nothing; the order in which you take them is the answer.

### Topo sort

- [Course Schedule](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/course-schedule/): All courses can be taken exactly when the graph of needs has no cycle.
- [Course Schedule II](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/course-schedule-ii/): Always take a course that needs nothing; the order in which you take them is the answer.
- [Find Eventual Safe States](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/find-eventual-safe-states/): A node is safe if no path from it can end up in a cycle.
- [Alien Dictionary](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/alien-dictionary/): The first different letter of two neighbouring words gives one rule; the rules give the order.

### BFS and DFS

#### DFS

- [Number of Provinces](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-provinces/): Start a walk from each city not seen yet; every start is one province.
- [Number of Islands](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-islands/): Each time you find new land, walk over the whole island and count one.
- [Number of Enclaves](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-enclaves/): Mark all land that can reach the edge; count the land that is left.
- [Max Area of Island](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/max-area-of-island/): Walk over each island, sink it as you go, and count its cells.
- [Connected Components in an Undirected Graph](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/connected-components-in-an-undirected-graph/): Count how many separate walks are needed, or how many groups are left after all unions.
- [Number of Provinces](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-provinces/): Start a walk from each city not seen yet; every start is one province.
- [Flood Fill](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/flood-fill/): Colour a pixel, then do the same for every neighbour with the old colour.
- [Number of Distinct Islands](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-distinct-islands/): Write down the moves of the walk; equal shapes give equal strings.

##### From the edges to the inner part of the matrix

- [Pacific Atlantic Water Flow](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/pacific-atlantic-water-flow/): Walk uphill from each ocean; cells reached from both are the answer.
- [Surrounded Regions](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/surrounded-regions/): Save the O cells that are connected to the edge, then turn all others into X.

#### BFS

##### Matrix BFS

- [Shortest Path in Binary Matrix](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/shortest-path-in-binary-matrix/): Every step costs the same, so breadth-first search reaches the goal by the shortest way.
- [Rotting Oranges](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/rotting-oranges/): Start from all rotten oranges at once; each BFS level is one minute.
- [Rotting Oranges](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/rotting-oranges/): Start from all rotten oranges at once; each BFS level is one minute.
- [01 Matrix](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/01-matrix/): Start from all zeros at once and let the distance grow outward.
- [Map of Highest Peak](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/map-of-highest-peak/): The highest allowed height of a cell is its distance to the nearest water.
- [Word Ladder](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/word-ladder/): Words are nodes, one changed letter is an edge, and BFS finds the shortest way.
- [Word Ladder II](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/word-ladder-ii/): BFS remembers every parent on a shortest way; walking back through them gives all chains.

### Shortest path algorithms

- [Shortest Path in an Undirected Graph](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/shortest-path-in-an-undirected-graph/): All edges count 1, so the BFS level is the distance.
- [Shortest Path in Directed Acyclic Graph](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/shortest-path-in-a-dag/): In topological order, every way into a node is known before the node is used.

<br>

- [Dijkstra Algorithm](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/dijkstra-algorithm/): Always finish the closest node that is not done yet; its distance can no longer get better.
- [Dijkstra on a Small City](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/ecograph-dijkstra/): Follow the distances, parents and heap as Dijkstra crosses a street map with zones.
- [Bellman-Ford](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/bellman-ford-walkthrough/): Relax every edge again and again until the distances settle.
- [Bellman-Ford: Negative Cycles](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/bellman-ford-cycle-detector/): If one extra pass still improves a distance, there is a negative cycle.
- [Floyd Warshall](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/floyd-warshall/): Allow one more stop at a time and see if any pair gets closer.

<br>

- [Print Shortest Path](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/print-shortest-path/): Remember from where each node was reached best, then walk back from the goal.
- [Shortest Path in Binary Matrix](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/shortest-path-in-binary-matrix/): Every step costs the same, so breadth-first search reaches the goal by the shortest way.
- [Path With Minimum Effort](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/path-with-minimum-effort/): Dijkstra, where a path costs its biggest single step instead of the sum.
- [Cheapest Flights Within K Stops](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/cheapest-flights-within-k-stops/): k stops means at most k + 1 flights, so improve all prices exactly k + 1 times.
- [Swim in Rising Water](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/swim-in-rising-water/): Dijkstra, where a way costs its highest cell instead of the sum.

<br>

- [Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/): Compute all distances with Floyd Warshall, then count for each city.

<br>

- [Number of Ways to Arrive at Destination (the ways[] fix)](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-ways-to-arrive-at-destination-ways-array/): Dijkstra plus a counter at every node: a shorter way replaces it, an equal way adds to it.
- [Number of Ways to Arrive at Destination (why paths get lost)](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-ways-to-arrive-at-destination-lost-paths/): Counting only at the goal misses every fork that closes before it.
- [Network Delay Time](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/network-delay-time/): Find the shortest time to every node; the slowest one decides.

<br>

- [Minimum Multiplications to Reach End](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/minimum-multiplications-to-reach-end/): The numbers 0 to 999 are nodes, and each multiplication is a step.

### Minimum spanning tree

#### Prim's algorithm

- [Minimum Spanning Tree (Prim's Algorithm)](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/minimum-spanning-tree-prims/): Grow one tree, always adding the cheapest edge to a node that is not in it yet.
- [Min Cost to Connect All Points](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/min-cost-to-connect-all-points/): Every pair of points is an edge; find the cheapest tree that connects them all.

#### Disjoint set and union

- [Number of Provinces](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-provinces/): Start a walk from each city not seen yet; every start is one province.
- [Redundant Connection](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/redundant-connection/): The first edge whose two ends are already connected closes the cycle.
- [Accounts Merge (emails as nodes)](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/accounts-merge-by-email/): Join every email of an account to its first one; a shared email then links two accounts.
- [Accounts Merge (account indexes as nodes)](https://space-fighter.github.io/DSA-VIZUALIZER/union-find/accounts-merge-by-index/): Remember which account an email came from; meeting it again joins the two accounts.
- [Connected Components in an Undirected Graph](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/connected-components-in-an-undirected-graph/): Count how many separate walks are needed, or how many groups are left after all unions.
- [Longest Consecutive Sequence](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/longest-consecutive-sequence/): Only start counting at a number that has no left neighbour.
- [Number of Operations to Make Network Connected](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-operations-to-make-network-connected/): Count the groups and the cables that are not needed; joining g groups takes g - 1 cables.
- [Making A Large Island](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/making-a-large-island/): Know the size of every island first; then a 0 joins the different islands around it.
- [Number of Islands II](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/number-of-islands-ii/): New land adds one island, and each union with a different neighbour island takes one away.
- [Most Stones Removed with Same Row or Column](https://space-fighter.github.io/DSA-VIZUALIZER/graphs/most-stones-removed-with-same-row-or-column/): Stones that share a row or column form a group; all but one of each group can go.

## Dynamic programming

### Problem table

#### 1. Fibonacci numbers

- [Climbing Stairs](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/climbing-stairs/): The ways from a step are the ways from the next step plus the ways from the one after.
- [House Robber](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/house-robber/): For each house: skip it, or take it and skip its neighbour.
- [Fibonacci Number](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/fibonacci-number/): Each number is the sum of the two before it, so never work one out twice.
- [Maximum Alternating Subsequence Sum](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/maximum-alternating-subsequence-sum/): All that matters is whether the next picked number is added or subtracted.

#### 2. Zero / one knapsack

- [Partition Equal Subset Sum](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/partition-equal-subset-sum/): Both halves must have half of the total, so look for one subset with that sum.
- [Target Sum](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/target-sum/): Every number gets a plus or a minus; count the ways that end at the target.

#### 3. Unbounded knapsack

- [Coin Change](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/coin-change/): Use the current coin again, or move on to the next one.
- [Coin Change II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/coin-change-ii/): Decide one coin at a time, so each combination is counted in only one order.
- [Minimum Cost For Tickets](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/minimum-cost-for-tickets/): On each travel day try the three passes and jump to the first day they do not cover.

#### 4. Longest common subsequence

- [Longest Common Subsequence](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/longest-common-subsequence/): Equal letters are taken together; if they differ, drop one from either text.
- [Longest Increasing Subsequence](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/longest-increasing-subsequence/): For each number, find the longest rising chain that starts there.
- [Edit Distance](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/edit-distance/): Equal letters cost nothing; otherwise try insert, delete and replace.
- [Distinct Subsequences](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/distinct-subsequences/): If the letters fit, count both ways: use this letter of s, or leave it out.

#### 5. Palindromes

- [Longest Palindromic Substring](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/longest-palindromic-substring/): Every palindrome has a middle, so grow outward from each possible one.
- [Palindromic Substrings](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/palindromic-substrings/): Grow outward from every middle and count each successful step.
- [Longest Palindromic Subsequence](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/longest-palindromic-subsequence/): Equal ends are taken together; otherwise drop one end.

### Fibonacci pattern

- [Climbing Stairs](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/climbing-stairs/): The ways from a step are the ways from the next step plus the ways from the one after.
- [Min Cost Climbing Stairs](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/min-cost-climbing-stairs/): Pay for this step, then continue on the cheaper of the next two.
- [House Robber](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/house-robber/): For each house: skip it, or take it and skip its neighbour.

### 0/1 knapsack

- [Partition Equal Subset Sum](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/partition-equal-subset-sum/): Both halves must have half of the total, so look for one subset with that sum.
- [Target Sum](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/target-sum/): Every number gets a plus or a minus; count the ways that end at the target.

### Unbounded knapsack

- [Coin Change](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/coin-change/): Use the current coin again, or move on to the next one.

### 1D DP

- [Climbing Stairs](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/climbing-stairs/): The ways from a step are the ways from the next step plus the ways from the one after.
- [Min Cost Climbing Stairs](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/min-cost-climbing-stairs/): Pay for this step, then continue on the cheaper of the next two.
- [Frog Jump (Height Cost)](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/frog-jump-height-cost/): From each stair try a jump of one or two and keep the cheaper total.
- [Minimal Cost (Frog Jump with K Steps)](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/frog-jump-k-steps/): Try every jump from 1 to k and keep the cheapest total.
- [Frog Jump](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/frog-jump/): Where the frog is does not say enough; the length of its last jump matters too.
- [House Robber](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/house-robber/): For each house: skip it, or take it and skip its neighbour.
- [House Robber II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/house-robber-ii/): The first and the last house are neighbours, so solve the street twice, each time without one of them.

### 2D DP

- [Geek's Training](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/geeks-training/): The best choice today depends only on what was done yesterday.

### Grids

- [Unique Paths](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/unique-paths/): The paths from a cell are the paths from the right cell plus those from the cell below.
- [Unique Paths II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/unique-paths-ii/): Paths from a cell are the paths going down plus the paths going right; an obstacle gives 0.
- [Minimum Falling Path Sum](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/minimum-falling-path-sum/): Each cell adds the cheapest of the three cells below it.
- [Triangle](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/triangle/): Fold the triangle from the bottom up, always adding the smaller number below.
- [Cherry Pickup II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/cherry-pickup-ii/): Move both robots at the same time, row by row, so one state holds both columns.

<br>

- [Maximal Square](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/maximal-square/): The biggest all-1s square starting at a cell depends on its three neighbours.
- [Count Square Submatrices with All Ones](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/count-square-submatrices-with-all-ones/): Each cell asks how big a square of 1s can start there; the answers add up to the count.

### Stocks questions

- [Best Time to Buy and Sell Stock](https://space-fighter.github.io/DSA-VIZUALIZER/arrays/best-time-to-buy-and-sell-stock/): Hold the cheapest day so far, and try to sell on every later day.
- [Best Time to Buy and Sell Stock II](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/best-time-to-buy-and-sell-stock-ii/): Eight solutions compared, from recursion with memo down to a one-pass greedy.

<br>

### LeetCode contests

#### 1D DP

- [Sum of Subarray Extremum Ratios III](https://space-fighter.github.io/DSA-VIZUALIZER/dynamic-programming/sum-of-subarray-extremum-ratios-iii/): The ratio is 1 only if all numbers are equal, so count the subarrays with equal numbers.

## Adding one

```
python3 tools/site.py add page.html --topic graphs --slug my-problem \
  --title "My Problem" --idea "One plain sentence."
```

Then put its slug in `tools/notes.txt`, under the group it belongs to, and run `python3 tools/site.py build`.

## The skill

[`skills/dsa-code-stepper/SKILL.md`](skills/dsa-code-stepper/SKILL.md) holds the full instructions for making these pages. Give it to any AI coding agent to build a new visualizer in the same style.

`index.html` and this file are generated from `catalog.json` and `tools/notes.txt`; do not edit them by hand.
