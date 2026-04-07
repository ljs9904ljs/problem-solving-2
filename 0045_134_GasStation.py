"""
https://leetcode.com/problems/gas-station/description/?envType=study-plan-v2&envId=top-interview-150

134. Gas Station

There are n gas stations along a circular route, where the amount of gas at the ith station is gas[i].

You have a car with an unlimited gas tank and it costs cost[i] of gas to travel from the ith station to its next (i + 1)th station. You begin the journey with an empty tank at one of the gas stations.

Given two integer arrays gas and cost, return the starting gas station's index if you can travel around the circuit once in the clockwise direction, otherwise return -1. If there exists a solution, it is guaranteed to be unique.

 

Example 1:

Input: gas = [1,2,3,4,5], cost = [3,4,5,1,2]
Output: 3
Explanation:
Start at station 3 (index 3) and fill up with 4 unit of gas. Your tank = 0 + 4 = 4
Travel to station 4. Your tank = 4 - 1 + 5 = 8
Travel to station 0. Your tank = 8 - 2 + 1 = 7
Travel to station 1. Your tank = 7 - 3 + 2 = 6
Travel to station 2. Your tank = 6 - 4 + 3 = 5
Travel to station 3. The cost is 5. Your gas is just enough to travel back to station 3.
Therefore, return 3 as the starting index.
Example 2:

Input: gas = [2,3,4], cost = [3,4,3]
Output: -1
Explanation:
You can't start at station 0 or 1, as there is not enough gas to travel to the next station.
Let's start at station 2 and fill up with 4 unit of gas. Your tank = 0 + 4 = 4
Travel to station 0. Your tank = 4 - 3 + 2 = 3
Travel to station 1. Your tank = 3 - 3 + 3 = 3
You cannot travel back to station 2, as it requires 4 unit of gas but you only have 3.
Therefore, you can't travel around the circuit once no matter where you start.
 

Constraints:

n == gas.length == cost.length
1 <= n <= 105
0 <= gas[i], cost[i] <= 104
The input is generated such that the answer is unique.
"""

class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        # [-2, -2, -2, 3, 3] -> [-6, 6]

        # [-2, -2, 3, -2, 3] -> [-4, 3, -2, 3]

        # [1, -2, 4, -2, -1] -> [1, -2, 4, -3]

        # [-1, -1, 1] -> [-2, 1]

        # * [3, -2, 1, -5, 3] -> [-2, 1, -5, 6]

        tmp = [g - c for g, c in zip(gas, cost)]

        if sum(tmp) < 0:
            return -1

        def get_next_idx(arr: list[int], i: int) -> int:
            n = len(arr)
            if 0 <= i <= n - 2:
                return i + 1
            else:
                return 0


        def compact(l: list[int]) -> list[int]:
            result = []

            i = 0
            cur = 0
            cur_idx = 0
            sign = 1 if l[0] >= 0 else -1
            while i < len(l):
                if l[i] < 0:
                    if sign == -1:
                        cur += l[i]
                    else:
                        result.append((cur, cur_idx))
                        sign = -1
                        cur = l[i]
                        cur_idx = i
                else:
                    if sign == 1:
                        cur += l[i]
                    else:
                        result.append((cur, cur_idx))
                        sign = 1
                        cur = l[i]
                        cur_idx = i
                i += 1

            if len(result) >= 1 and ((result[0][0] >= 0 and cur >= 0) or (result[0][0] < 0 and cur < 0)):
                result.append((result.pop(0)[0] + cur, cur_idx) )
            else:
                result.append((cur, cur_idx))
            return result
        
        
        tmp = compact(tmp)
        for i in range(len(tmp)):
            val, idx = tmp[i]

            if val >= 0:
                if val + tmp[get_next_idx(tmp, i)][0] >= 0:
                    return idx
                else:
                    continue
            else:
                continue
        
        return -1

        