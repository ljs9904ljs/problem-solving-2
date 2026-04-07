"""
https://leetcode.com/problems/minimum-genetic-mutation/description/?source=submission-noac

433. Minimum Genetic Mutation

A gene string can be represented by an 8-character long string, with choices from 'A', 'C', 'G', and 'T'.

Suppose we need to investigate a mutation from a gene string startGene to a gene string endGene where one mutation is defined as one single character changed in the gene string.

For example, "AACCGGTT" --> "AACCGGTA" is one mutation.
There is also a gene bank bank that records all the valid gene mutations. A gene must be in bank to make it a valid gene string.

Given the two gene strings startGene and endGene and the gene bank bank, return the minimum number of mutations needed to mutate from startGene to endGene. If there is no such a mutation, return -1.

Note that the starting point is assumed to be valid, so it might not be included in the bank.

 

Example 1:

Input: startGene = "AACCGGTT", endGene = "AACCGGTA", bank = ["AACCGGTA"]
Output: 1
Example 2:

Input: startGene = "AACCGGTT", endGene = "AAACGGTA", bank = ["AACCGGTA","AACCGCTA","AAACGGTA"]
Output: 2
 

Constraints:

0 <= bank.length <= 10
startGene.length == endGene.length == bank[i].length == 8
startGene, endGene, and bank[i] consist of only the characters ['A', 'C', 'G', 'T'].

"""

from itertools import permutations


class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        
        # n = len(startGene)

        # diffs = []
        # for i in range(n):
        #     if startGene[i] != endGene[i]:
        #         diffs.append(i)
    
        
        # bankSet = set(bank)


        # def new_str(old_str: str, target_idx: int, new_char: str) -> str:
        #     return old_str[:target_idx] + new_char + old_str[target_idx + 1:]


        # def search(curGene: str, remainingDiffs: list[int]) -> int:
        #     if len(remainingDiffs) == 0:
        #         return 0
            
        #     mn = 10005

        #     q = []
        #     for i in range(len(remainingDiffs)):
        #         target = remainingDiffs[i]
        #         tmp = new_str(curGene, target, endGene[target])
        #         if tmp in bankSet:
        #             q.append((tmp, remainingDiffs[:i] + remainingDiffs[i + 1:], 1) )
            
        #     while q:
        #         newCurGene, newRemainingDiffs, mut = q.pop(0)

        #         if len(newRemainingDiffs) == 0 and newCurGene == endGene:
        #             mn = min(mn, mut)

        #         for i in range(len(newRemainingDiffs)):
        #             temp = newCurGene[:]
        #             temp = new_str(temp, newRemainingDiffs[i], endGene[newRemainingDiffs[i]])

        #             if temp in bankSet:
        #                 nextDiffs = newRemainingDiffs[:i] + newRemainingDiffs[i + 1:]
                        
        #                 q.append((temp, nextDiffs, mut + 1) )

        #     return mn
        
        # result = search(startGene, diffs)
        # return - 1 if result == 10005 else result

        # n = len(bank)
        # bank_set = set(bank)
        self.is_success = False
        self.mn = 10005

        def is_diff_one(a: str, b: str) -> bool:
            cnt = 0
            for i in range(len(a)):
                cnt += 1 if a[i] != b[i] else 0
            
            return cnt == 1


        def dfs(curgene: str, mybank: list[str], cnt: int) -> int:
            if curgene == endGene:
                self.is_success = True
                return cnt
            
            for i in range(len(mybank)):
                if is_diff_one(curgene, mybank[i]):
                    result = dfs(mybank[i], mybank[:i] + mybank[i+1:], cnt + 1)
                    if result != -1:
                        self.mn = min(self.mn, result)
            
            return -1
        
        dfs(startGene, bank, 0)

        return self.mn if self.is_success else -1

