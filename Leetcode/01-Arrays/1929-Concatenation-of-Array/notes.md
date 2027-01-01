# 1929. Concatenation of Array

- **Platform:** LeetCode
- **Problem:** [Concatenation of Array](https://leetcode.com/problems/concatenation-of-array/)
- **Difficulty:** Easy
- **Primary topic:** Arrays
- **Concept:** Python list concatenation

## 1. Problem summary

You are given a list named `nums` containing `n` integers.

Create and return a new list named `ans` that contains the complete contents of `nums` twice, in the same order.

For example:

```python
nums = [1, 2, 1]
ans = [1, 2, 1, 1, 2, 1]
```

The resulting list has twice as many elements as the original list.

## 2. Concept: list concatenation

In Python, the `+` operator can concatenate two lists.

```python
first = [1, 2, 3]
second = [4, 5, 6]

combined = first + second

print(combined)
# [1, 2, 3, 4, 5, 6]
```

Concatenation means joining the elements of lists in sequence. It does not add corresponding elements together.

### Important distinction

```python
[1, 2] + [3, 4]  # [1, 2, 3, 4]
```

This joins two lists. It does not produce `[4, 6]`.

The `+` operator creates a **new list**. It does not modify either original list.

```python
nums = [1, 2, 3]
result = nums + nums

print(result)  # [1, 2, 3, 1, 2, 3]
print(nums)    # [1, 2, 3]
```

Both halves of `result` contain the same values and order as `nums`.

## 3. Approach: concatenate the list with itself

The problem asks for two consecutive copies of the input list.

We can express that directly:

```python
ans = nums + nums
```

### Step-by-step example

Suppose:

```python
nums = [1, 2, 1]
```

The operation is:

```python
ans = nums + nums
```

Python joins the first list with the second:

```text
First copy:   [1, 2, 1]
Second copy:  [1, 2, 1]
              -----------
Result:       [1, 2, 1, 1, 2, 1]
```

The result contains `2 * n` elements. If the input has 3 elements, the output has 6.

## 4. LeetCode solution

```python
class Solution:
    def getConcatenation(self, nums):
        return nums + nums
```

### Understanding the class structure

LeetCode expects the solution inside a class named `Solution` for this problem.

- `class Solution:` defines the class expected by the platform.
- `def getConcatenation(self, nums):` defines the method LeetCode calls.
- `self` refers to the current object and is supplied automatically by Python.
- `nums` is the input list.
- `return nums + nums` returns the concatenated list.

You do not need to create a `Solution` object when submitting this code to LeetCode. The platform handles that.

For your own local experiments, you can call it like this:

```python
solution = Solution()
print(solution.getConcatenation([1, 2, 1]))
```

## 5. Complexity analysis

Let `n` be the number of elements in `nums`.

| Complexity | Result | Reason |
|---|---|---|
| Time | `O(n)` | Python must copy the references for all `n` elements twice into the new list. |
| Auxiliary space | `O(n)` | The returned list contains `2n` elements, so its size grows linearly with `n`. |

The output itself requires `2n` positions. Therefore, the result storage is `O(n)`.

## 6. Alternative: build the result using a loop

The `+` approach is concise and suitable for this problem. A loop makes the copying process more explicit:

```python
def get_concatenation(nums):
    ans = []

    for value in nums:
        ans.append(value)

    for value in nums:
        ans.append(value)

    return ans
```

This also takes `O(n)` time and `O(n)` output space.

You do not need to use the longer version for your LeetCode submission. It is included to help connect list concatenation with array traversal and `append()`.

## 7. Examples

### Example 1

```text
Input:  nums = [1, 2, 1]
Output:        [1, 2, 1, 1, 2, 1]
```

### Example 2

```text
Input:  nums = [1, 3, 2, 1]
Output:        [1, 3, 2, 1, 1, 3, 2, 1]
```

### Example 3

```text
Input:  nums = [5]
Output:        [5, 5]
```

## 8. Key takeaways

- Python lists can be joined using the `+` operator.
- List concatenation preserves the order of elements.
- `nums + nums` creates a new list containing two copies of `nums`.
- Concatenation is different from element-wise arithmetic.
- The original input list remains unchanged.
- Concatenating two lists of length `n` takes `O(n)` time and creates a result of length `2n`.

## 9. Problem record

- **LeetCode number:** 1929
- **Status:** Solved
- **Language:** Python 3
- **Approach:** Built-in list concatenation
- **Time complexity:** `O(n)`
- **Space complexity:** `O(n)` for the returned list

---
Next topic in the Arrays section: continue with basic array traversal and searching before moving to the next problem.
