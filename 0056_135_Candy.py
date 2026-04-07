"""
https://leetcode.com/problems/candy/description/?envType=study-plan-v2&envId=top-interview-150

135. Candy

There are n children standing in a line. Each child is assigned a rating value given in the integer array ratings.

You are giving candies to these children subjected to the following requirements:

Each child must have at least one candy.
Children with a higher rating get more candies than their neighbors.
Return the minimum number of candies you need to have to distribute the candies to the children.

 

Example 1:

Input: ratings = [1,0,2]
Output: 5
Explanation: You can allocate to the first, second and third child with 2, 1, 2 candies respectively.
Example 2:

Input: ratings = [1,2,2]
Output: 4
Explanation: You can allocate to the first, second and third child with 1, 2, 1 candies respectively.
The third child gets 1 candy because it satisfies the above two conditions.
 

Constraints:

n == ratings.length
1 <= n <= 2 * 104
0 <= ratings[i] <= 2 * 104
"""


class Solution:
    def candy(self, ratings: List[int]) -> int:


        """
            Principle: The higher the rating is, the more candies I have.
        """

        n = len(ratings)
        candies = [1] * n

        for i in range(1, n):
            if ratings[i - 1] < ratings[i]:
                candies[i] = candies[i - 1] + 1
        
        for i in range(n - 1, 0, -1):
            if ratings[i - 1] > ratings[i]:
                candies[i - 1] = max(candies[i] + 1, candies[i - 1])
        
        return sum(candies)




#         if len(ratings) == 1:
#             return 1
        
#         n = len(ratings)
#         candy_cnt = n

#         mn = min(ratings)
#         ratings = [r - mn for r in ratings]


#         """

#             -_- (0개 할당)   ,                    _ _ -  (0개 할당)  ,      _ ㅡ -  ( 왼쪽 거 + 1 <=  <= 오른쪽 거 - 1)
   
#              _ㅡ_   max(왼쪽, 오른쪽) + 1   ,      ㅡ ㅡ_   오른쪽 + 1   ,     - ㅡ _  (오른쪽 거 + 1 <=  <= 왼쪽 거 - 1)

#               - ㅡ ㅡ  (0개 할당)     ,            ㅡ ㅡ ㅡ  (0개)   ,        _ ㅡ ㅡ   (왼쪽 거 + 1)

#         """

#         def is_set_zero(i: int) -> bool:
#             if ( (ratings[i - 1] > ratings[i] and ratings[i] < ratings[i + 1]) or
#                 (ratings[i - 1] == ratings[i] and ratings[i] < ratings[i + 1]) or
#                 (ratings[i - 1] > ratings[i] and ratings[i] == ratings[i + 1]) or
#                 (ratings[i - 1] == ratings[i] and ratings[i] == ratings[i + 1]) ):
#                 return True
#             else:
#                 return False    


#         tmp = [None] * n

#         for i in range(n):
#             if i == 0:
#                 if ratings[i] > ratings[i + 1]:
#                     tmp[i] = None
#                 else:
#                     tmp[i] = 0
#             elif i == n - 1:
#                 if ratings[i - 1] < ratings[i]:
#                     tmp[i] = None
#                 else:
#                     tmp[i] = 0
#             else:
#                 tmp[i] = 0 if is_set_zero(i) else None

#         print(tmp)

#         while None in tmp:
#             for i in range(n):
                
#                 if tmp[i] == 0:
#                     continue
#                 else:
#                     if i == 0:
#                         if ratings[i] > ratings[i + 1]:
#                             tmp[i] = tmp[i + 1] + 1 if tmp[i + 1] is not None else None
#                         else:
#                             tmp[i] = 0
#                     elif i == n - 1:
#                         if ratings[i - 1] < ratings[i]:
#                             tmp[i] = tmp[i - 1] + 1 if tmp[i - 1] is not None else None
#                         else:
#                             tmp[i] = 0
#                     else:
#                         if (ratings[i - 1] < ratings[i] and ratings[i] < ratings[i + 1]):
#                             tmp[i] = tmp[i - 1] + 1 if tmp[i - 1] is not None else None
#                         elif (ratings[i - 1] < ratings[i] and ratings[i] > ratings[i + 1]):
#                             tmp[i] = max(tmp[i - 1], tmp[i + 1] ) + 1 if tmp[i - 1] is not None and tmp[i + 1] is not None else None
#                         elif ratings[i - 1] == ratings[i] and ratings[i] > ratings[i + 1]:
#                             tmp[i] = tmp[i + 1] + 1 if tmp[i + 1] is not None else None
#                         elif ratings[i - 1] > ratings[i] and ratings[i] > ratings[i + 1]:
#                             tmp[i] = tmp[i + 1] + 1 if tmp[i + 1] is not None else None
#                         elif ratings[i - 1] < ratings[i] and ratings[i] == ratings[i + 1]:
#                             tmp[i] = tmp[i - 1] + 1 if tmp[i - 1] is not None else None
                
                
#                 # print(tmp)

#         for check in tmp:
#             assert check is not None

#         candy_cnt += sum(tmp)
#         return candy_cnt

# #  """

# #             -_- (0개 할당)   ,    _ _ -  (0개 할당)  ,   _ ㅡ -  ( 왼쪽 거 + 1 <=  <= 오른쪽 거 - 1)

# #              _ㅡ_   max(왼쪽, 오른쪽) + 1   ,        ㅡ ㅡ_   오른쪽 + 1   ,     - ㅡ _  (오른쪽 거 + 1 <=  <= 왼쪽 거 - 1)

# #               - ㅡ ㅡ  (0개 할당)     ,   ㅡ ㅡ ㅡ  (0개)   , _ ㅡ ㅡ   (왼쪽 거 + 1)

# #         """


# #         """
# #             1, 0, 2

# #         a+1, a, a + 1


# #         """