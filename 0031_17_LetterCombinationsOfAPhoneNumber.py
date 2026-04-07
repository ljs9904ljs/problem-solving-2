"""
https://leetcode.com/problems/letter-combinations-of-a-phone-number/description/?envType=study-plan-v2&envId=top-interview-150

17. Letter Combinations of a Phone Number

Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.


 

Example 1:

Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
Example 2:

Input: digits = "2"
Output: ["a","b","c"]
 

Constraints:

1 <= digits.length <= 4
digits[i] is a digit in the range ['2', '9'].
"""

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        d = dict()
        d["2"] = ["a","b","c"]
        d["3"] = ["d", "e", "f"]
        d["4"] = "g h i".split()
        d["5"] = "j k l".split()
        d["6"] = "m n o".split()
        d["7"] = "p q r s".split()
        d["8"] = "t u v".split()
        d["9"] = "w x y z".split()

        result = []

        def recursion(i: int, s: str):
            if len(s) == len(digits):
                result.append(s)
                return None
            
            for alphabet in d[digits[i]]:
                recursion(i + 1, s + alphabet)

        
        recursion(0, "")

        return result

            
