"""
https://leetcode.com/problems/maximum-capacity-within-budget/description/

3814. Maximum Capacity Within Budget

You are given two integer arrays costs and capacity, both of length n, where costs[i] represents the purchase cost of the ith machine and capacity[i] represents its performance capacity.

You are also given an integer budget.

You may select at most two distinct machines such that the total cost of the selected machines is strictly less than budget.

Return the maximum achievable total capacity of the selected machines.

 

Example 1:

Input: costs = [4,8,5,3], capacity = [1,5,2,7], budget = 8

Output: 8

Explanation:

Choose two machines with costs[0] = 4 and costs[3] = 3.
The total cost is 4 + 3 = 7, which is strictly less than budget = 8.
The maximum total capacity is capacity[0] + capacity[3] = 1 + 7 = 8.
Example 2:

Input: costs = [3,5,7,4], capacity = [2,4,3,6], budget = 7

Output: 6

Explanation:

Choose one machine with costs[3] = 4.
The total cost is 4, which is strictly less than budget = 7.
The maximum total capacity is capacity[3] = 6.
Example 3:

Input: costs = [2,2,2], capacity = [3,5,4], budget = 5

Output: 9

Explanation:

Choose two machines with costs[1] = 2 and costs[2] = 2.
The total cost is 2 + 2 = 4, which is strictly less than budget = 5.
The maximum total capacity is capacity[1] + capacity[2] = 5 + 4 = 9.
 

Constraints:

1 <= n == costs.length == capacity.length <= 105
1 <= costs[i], capacity[i] <= 105
1 <= budget <= 2 * 105
"""

from bisect import bisect_left


class Solution:
    def maxCapacity(self, costs: List[int], capacity: List[int], budget: int) -> int:
        pairs = list(sorted(zip(costs, capacity), key=lambda x: (x[1], x[0]) ) )

        tmp = []
        cur_min_cost_idx = 0
        for i, pair in enumerate(pairs[::-1]):
            cost, capa = pair
            if i == 0:
                tmp.append((cost, capa, len(pairs) - 1 - 0))
            else:
                tmp.append((cost, capa, len(pairs) - 1 - i if pairs[tmp[-1][2]][0] > cost else tmp[-1][2] ))
        
        pairs[:] = list(reversed(tmp))


        def binary_search_mutated(arr: list[int], target: int, start: int) -> int:
            # bisect에서 'lo'라는 파라미터 값을 주어서 시작 지점을 정해줄 수 있다는 것도 최적화 포인트였다. 리스트 슬라이싱해서 파라미터로 넣는 고생/컴퓨팅을 안 해도 된다.
            pos = bisect_left(arr, target, lo=start)
            return pos if 0 <= pos < len(arr) and arr[pos] >= target else -1


        def check(target_capa: int) -> bool:
            # Can we achieve 'target_capa' within the 'budget'?

            # TODO: 설마 capa 값이 같은데 cost 값이 다른 machine이 존재하나??? -> 존재함.
            # TODO: 일단 같은 capa를 가지고 있는 원소조차 없다고 가정하고 코딩하자. 필요하면, 나중에 수정... -> 같은 capa 값을 가지는 machine들 존재함.
            sorted_capas = [elem[1] for elem in pairs]

            for i in range(len(pairs)):
                cost, capa, _ = pairs[i]

                if target_capa - capa <= 0:
                    if 0 < cost < budget:
                        return True
                else:
                    pos = binary_search_mutated(sorted_capas, target_capa - capa, i + 1)
                    if pos == -1:
                        continue

                    min_cost_idx = pairs[pos][2] # cost 기준 min값을 빠르게 찾기위해 pair[2]에 min_cost_idx를 기록해둠. minimum suffix array 방식 채택.
                    one_pair = pairs[min_cost_idx]
                    # one_pair = min(pairs[pos:], key=lambda x: x[0])
                    partial_cost = cost + one_pair[0]
                    if 0 < partial_cost < budget:
                        return True

            return False

        """
        costs 8 1 2
        capas 4 6 7
        budget 9


        """

        l = 1
        r = sum(capacity)
        INF = 10 ** 12 + 5
        mx = -INF

        while l <= r:
            mid = (l + r) // 2

            if check(mid):
                mx = max(mx, mid)
                l = mid + 1
            else:
                r = mid - 1
        
        return mx if mx != -INF else 0