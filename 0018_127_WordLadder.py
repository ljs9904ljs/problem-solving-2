"""
https://leetcode.com/problems/word-ladder/description/?envType=study-plan-v2&envId=top-interview-150

127. Word Ladder

A transformation sequence from word beginWord to word endWord using a dictionary wordList is a sequence of words beginWord -> s1 -> s2 -> ... -> sk such that:

Every adjacent pair of words differs by a single letter.
Every si for 1 <= i <= k is in wordList. Note that beginWord does not need to be in wordList.
sk == endWord
Given two words, beginWord and endWord, and a dictionary wordList, return the number of words in the shortest transformation sequence from beginWord to endWord, or 0 if no such sequence exists.

 

Example 1:

Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
Output: 5
Explanation: One shortest transformation sequence is "hit" -> "hot" -> "dot" -> "dog" -> cog", which is 5 words long.
Example 2:

Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]
Output: 0
Explanation: The endWord "cog" is not in wordList, therefore there is no valid transformation sequence.
 

Constraints:

1 <= beginWord.length <= 10
endWord.length == beginWord.length
1 <= wordList.length <= 5000
wordList[i].length == beginWord.length
beginWord, endWord, and wordList[i] consist of lowercase English letters.
beginWord != endWord
All the words in wordList are unique.

"""


from collections import deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        if endWord not in set(wordList):
            return 0

        self.level = 0
        self.is_success = False

        def is_one_char_diff(aWord: str, bWord: str) -> bool:
            if len(aWord) != len(bWord):
                return False
            
            cnt = 0
            for i in range(len(aWord)):
                if aWord[i] != bWord[i]:
                    cnt += 1

            return cnt == 1


        visited = dict()
        visited[beginWord] = False
        for word in wordList:
            visited[word] = False

        q = deque()
        q.append((beginWord, 0))
        visited[beginWord] = True

        while q:
            w, l = q.popleft()

            if w == endWord:
                self.is_success = True
                self.level = l
                break

            for word in wordList:
                if not visited[word] and is_one_char_diff(w, word):
                    q.append((word, l + 1))
                    visited[word] = True


        return self.level + 1 if self.is_success else 0