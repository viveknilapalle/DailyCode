"""
Problem: 1929. Concatenation of Array
LeetCode: https://leetcode.com/problems/concatenation-of-array/
Difficulty: Easy
Topic: Arrays

Approach:
Use Python list concatenation (+) to join nums with another copy of nums.
The original list is not modified; a new list is returned.

"""

class Solution:
    def getConcatenation(self, nums):
        return nums + nums


# Optional local testing (not needed when submitting to LeetCode).
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 2, 1], [1, 2, 1, 1, 2, 1]),
        ([1, 3, 2, 1], [1, 3, 2, 1, 1, 3, 2, 1]),
        ([5], [5, 5]),
    ]

    for nums, expected in test_cases:
        result = solution.getConcatenation(nums)
        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print(f"Passed:   {result == expected}")
        print()
