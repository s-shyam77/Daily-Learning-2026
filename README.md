# Daily-Learning-2026
# Daily Learning 2026

My coding journey as a B.Tech CSE student.

## Current Focus
- Data Structures and Algorithms
- Python and C++
- Web Development
- GitHub Projects

## Goal
Build projects, improve problem-solving skills, and prepare for internships.

## October 25, 2026

- Solved LeetCode #1480: Running Sum of 1d Array.
- Practiced Python loops and list indexing.
- Learned cumulative sums using the previous element.
- Analyzed time complexity: O(n).

## Next Goal
- Practice another Easy array problem.
- Improve DSA logic step by step.
## October 26, 2026

- Solved LeetCode #1672: Richest Customer Wealth.
- Practiced Python 2D lists and nested data.
- Learned to use `sum()` and `max()`.
- Improved problem-solving skills.

## Next Goal
- Practice more Easy problems and learn new Python concepts.
- ## October 27, 2026

- Solved LeetCode #2114: Maximum Number of Words Found in Sentences.
- Practiced Python strings and the `split()` method.
- Learned word counting using `len()` and maximum value tracking.
- Improved loop-based problem-solving skills.

## Next Goal
- Practice more Easy LeetCode problems.
- Revise Python strings, lists, and loops.

- ## October 27, 2026 — Python Practice

### Python List Methods

- `append()` — Adds an element to the end of a list.
- `insert()` — Adds an element at a specific position.
- `remove()` — Removes a specified element.
- `pop()` — Removes and returns an element.
- `sort()` — Sorts the list in ascending order.

### Today's Learning
- Revised Python list methods.
- Practiced basic list operations.
- Continued my daily coding journey.

## October 28, 2026

- Solved LeetCode #136: Single Number.
- Practiced Python loops and the XOR operator.
- Learned how duplicate numbers cancel using XOR.
- Continued building problem-solving skills.

### Next Goal
- Practice more array problems.
- Improve Python and DSA fundamentals.

## October 30, 2026

- Practiced LeetCode #1929: Concatenation of Array.
- Learned Python list concatenation.
- Practiced array indexing and list operations.
- Improved problem-solving skills.
- Maintaining consistency in DSA practice.

## Next Goal
- Practice more Easy Array problems.
- Improve Python logic.
- Continue daily GitHub contributions.
- ## November 4, 2026

- Solved LeetCode #136: Single Number.
- Practiced Python lists and loops.
- Learned the list count() method.
- Revised if conditions and return statements.
- Improved problem-solving skills using Python.

### Next Goal
- Practice more Python array problems.
- Learn efficient approaches using XOR.
- ## Day 12 – November 5, 2026

### LeetCode #1563 – Stone Game V

- Language: Python
- Difficulty: Hard
- Topics: Dynamic Programming, Prefix Sum, Binary Search
- Learned 2D DP.
- Practiced Recursion and Memoization.
- Understood Prefix Sum for range calculations.
- Learned Binary Search optimization.
- Improved an O(n^3) approach to O(n^2 log n).
- Space Complexity: O(n^2).

### Key Learning
Learned how to optimize a correct but slow solution
using Binary Search and precomputed DP tables.

## Day 06 - November 6, 2026

### LeetCode #121 - Best Time to Buy and Sell Stock

- Language: Python
- Topic: Arrays and Greedy
- Concept: Finding maximum profit by tracking minimum buying price.
- Time Complexity: O(n)
- Space Complexity: O(1)
- Status: Completed

### Key Learning
Learned how to track the minimum price
and calculate maximum profit in a single pass.

### Day  — November 7, 2026

**LeetCode #36 – Valid Sudoku**

- **Language:** Python
- **Topic:** Arrays, Hash Sets, Matrix
- **Concepts Learned:**
  - Using Python sets to detect duplicates.
  - Traversing a 2D matrix using nested loops.
  - Checking rows, columns and 3×3 sub-boxes.
  - Using floor division (`//`) to calculate box indexes.
- **Approach:** Used three sets collections to track numbers in rows, columns and 3×3 boxes.
- **Time Complexity:** O(1) for fixed 9×9 Sudoku.
- **Space Complexity:** O(1) for fixed 9×9 Sudoku.

**Learning:** Practiced matrix traversal and duplicate detection using Python sets.

### Day 9 – November 8, 2026
- **LeetCode Problem:** [#9 - Palindrome Number](https://leetcode.com/problems/palindrome-number/)
- **Language:** Python
- **Concepts:** While Loop, Modulo (%), Integer Division (//)
- **Approach:** Reversed the number mathematically and compared it with the original number.
- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)
- **Learning:** Learned how to reverse an integer without converting it into a string.

- ### Day 10 – November 9, 2026
- **LeetCode Problem:** [#27 - Remove Element](https://leetcode.com/problems/remove-element/)
- **Language:** Python
- **Topic:** Arrays, Two Pointers
- **Concepts:** For Loop, If Condition, Indexing
- **Approach:** Used a pointer to place all elements that are not equal to the given value at the beginning of the array.
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)
- **Learning:** Practiced in-place array modification using the two-pointer technique.
- ### Day 11 – November 10, 2026
- **LeetCode Problem:** [#66 - Plus One](https://leetcode.com/problems/plus-one/)
- **Language:** Python
- **Topic:** Arrays, Carry Logic
- **Concepts:** For Loop, If-Else, List Indexing
- **Approach:** Traversed the list from right to left. If a digit was less than 9, incremented it by 1. If it was 9, changed it to 0 and continued handling the carry.
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) auxiliary space
- **Learning:** Practiced reverse traversal, carry handling, and in-place list modification.
- ### Day 13 – November 12, 2026

**LeetCode #326 – Power of Three**

- Language: Python
- Approach: Mathematical / Divisibility
- Learned how to check whether a number is a power of three.
- Time Complexity: O(1)
- Space Complexity: O(1)
- ## Day 14 - LeetCode 137

- Problem: Single Number II
- Language: Python
- Concepts: Bit Manipulation, XOR, Bitwise AND, NOT
- Time Complexity: O(n)
- Space Complexity: O(1)
- Learned how to find a unique number when every other number appears three times.

- Solved LeetCode Problem 371 - Sum of Two Integers using Python. Implemented bit manipulation to perform addition without using the + or - operators. Practiced XOR, AND, left shift operations, carry generation, and 32-bit integer masking to handle negative numbers and overflow. Improved understanding of low-level arithmetic and bitwise operations.
- # LeetCode 54 - Spiral Matrix
# Approach: Spiral Traversal
# Time Complexity: O(m * n)
# Space Complexity: O(m * n)
class Solution:
    def spiralOrder(self, matrix):
        res = []

        while matrix:
            res += matrix.pop(0)

            if matrix:
                matrix = list(zip(*matrix))[::-1]

        return res
        
### Day 20 - LeetCode 29: Divide Two Integers

- **Problem:** Divide Two Integers
- **Language:** Python
- **Concepts Learned:**
  - Bit Manipulation
  - Left Shift Operator
  - Binary Doubling
  - Integer Overflow
  - Time Complexity Optimization

- **Approach:** Used bit shifting and repeated subtraction
  to calculate division without using multiplication,
  division, or modulo operators.

- **Time Complexity:** O(log² N)
- **Space Complexity:** O(1)

**Status:** Solved ✅


## Day 20 - LeetCode 509: Fibonacci Number

- **Problem:** Fibonacci Number
- **Platform:** LeetCode
- **Problem Number:** 509
- **Language:** Python 3
- **Approach:** Iterative Approach
- **Concepts Learned:**
  - Fibonacci Sequence
  - Loops and Iteration
  - Multiple Variable Assignment
  - Space Optimization
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)
- **Status:** Solved ✅

        Day 21: Solved LeetCode 67 – Add Binary using Python. Practiced binary-to-decimal conversion, addition of binary numbers, and string manipulation. Improved problem-solving skills and understanding of number systems.


  Day 23 - LeetCode 8: String to Integer (atoi)
Topics: Strings, Two Pointers, Integer Overflow
Language: Python

class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.strip()

        if not s:
            return 0

        sign = 1
        i = 0

        if s[0] == '-':
            sign = -1
            i = 1
        elif s[0] == '+':
            i = 1

        num = 0

        while i < len(s) and s[i].isdigit():
            num = num * 10 + int(s[i])
            i += 1

        num *= sign

        INT_MIN = -2**31
        INT_MAX = 2**31 - 1

        if num < INT_MIN:
            return INT_MIN
        if num > INT_MAX:
            return INT_MAX

        return num

        ### Day 23 – LeetCode 26: Remove Duplicates from Sorted Array
- **Language:** Python
- **Concept:** Two Pointers
- **Approach:** In-place modification
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)

**Learning:** Practiced removing duplicate elements from a sorted array using the two-pointer technique.
### Day 58 - LeetCode #58
- Problem: Length of Last Word
- Language: Python
- Concepts: String, strip(), split(), len()
- Time Complexity: O(n)
- Space Complexity: O(n)


| 29 Nov 2026 | LeetCode 18 | 4Sum | Python | Sorting + Two Pointers |
Date	Platform	Problem	Topic	Language
01 Dec 2026	LeetCode	#542 – 01 Matrix	BFS, Matrix	Python

### Day - 3 | LeetCode 16: 3Sum Closest
- Language: C
- Approach: Sorting + Two Pointers
- Time Complexity: O(n²)
- Space Complexity: Depends on sorting implementation
- Learned: qsort(), Two Pointers, Absolute Difference.

### Day 04 - December 2026
- **Problem:** 223. Rectangle Area
- **Language:** Python
- **Concepts:** Coordinate Geometry, Overlapping Rectangles
- **Key Learning:** Calculating the common area between two rectangles.
- **Status:** Solved ✅


Worked on ScamShield AI.
- Connected React frontend with FastAPI backend.
- Integrated text scanning API.
- Implemented suspicious keyword detection.
- Added High, Medium and Low risk results.
- Tested backend API successfully.

