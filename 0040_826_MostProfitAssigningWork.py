"""
https://leetcode.com/problems/most-profit-assigning-work/description/

826. Most Profit Assigning Work

You have n jobs and m workers. You are given three arrays: difficulty, profit, and worker where:

difficulty[i] and profit[i] are the difficulty and the profit of the ith job, and
worker[j] is the ability of jth worker (i.e., the jth worker can only complete a job with difficulty at most worker[j]).
Every worker can be assigned at most one job, but one job can be completed multiple times.

For example, if three workers attempt the same job that pays $1, then the total profit will be $3. If a worker cannot complete any job, their profit is $0.
Return the maximum profit we can achieve after assigning the workers to the jobs.

 

Example 1:

Input: difficulty = [2,4,6,8,10], profit = [10,20,30,40,50], worker = [4,5,6,7]
Output: 100
Explanation: Workers are assigned jobs of difficulty [4,4,6,6] and they get a profit of [20,20,30,30] separately.
Example 2:

Input: difficulty = [85,47,57], profit = [24,66,99], worker = [40,25,25]
Output: 0
 

Constraints:

n == difficulty.length
n == profit.length
m == worker.length
1 <= n, m <= 104
1 <= difficulty[i], profit[i], worker[i] <= 105
"""


from bisect import bisect_right


class Solution:
    def maxProfitAssignment(self, difficulty: List[int], profit: List[int], worker: List[int]) -> int:

        d_p_pairs = list(sorted(zip(difficulty, profit), key=lambda x: (x[0], x[1])))
        tmp = []
        for i, d_p_pair in enumerate(d_p_pairs):
            d, p = d_p_pair
            if i == 0:
                tmp.append((d, p, 0))
            else:
                pre_max_profit_idx = tmp[-1][2]
                idx = i if d_p_pairs[pre_max_profit_idx][1] < d_p_pairs[i][1] else pre_max_profit_idx
                tmp.append((d, p, idx))
        

        def binary_search(arr: list[int], target: int) -> int:
            pass
        
        def do() -> int:
            # Can we make 'target_profit' or more under our conditions?
            # -> Just we can find the max profit sum! Parametric search is not needed!
            # We can just find the solution of this problem directly!

            result = 0

            diffs = [d for d, p in d_p_pairs]
            for w in worker:
                pos = bisect_right(diffs, w)
                if pos == 0:
                    # The i-th worker cannot do any work!
                    # The i-th worker is useless...
                    pass
                else:
                    max_profit_idx = tmp[pos - 1][2]
                    p = d_p_pairs[max_profit_idx][1]
                    result += p

            return result
            

        return do()