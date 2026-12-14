
from collections import defaultdict, deque

class Solution:
    def findLadders(self, beginWord, endWord, wordList):

        wordSet = set(wordList)

        if endWord not in wordSet:
            return []

        queue = deque([beginWord])

        # Store shortest distance of each word
        distance = {beginWord: 0}

        # Store only shortest-path parents
        parents = defaultdict(list)

        found = False

        # BFS
        while queue:

            word = queue.popleft()
            d = distance[word]

            if found and d >= distance.get(endWord, float('inf')):
                break

            for i in range(len(word)):
                for c in "abcdefghijklmnopqrstuvwxyz":

                    if c == word[i]:
                        continue

                    newWord = word[:i] + c + word[i+1:]

                    if newWord not in wordSet:
                        continue

                    if newWord not in distance:
                        distance[newWord] = d + 1
                        parents[newWord].append(word)
                        queue.append(newWord)

                    elif distance[newWord] == d + 1:
                        parents[newWord].append(word)

                    if newWord == endWord:
                        found = True

        if not found:
            return []

        # Backtracking
        result = []
        path = [endWord]

        def dfs(word):

            if word == beginWord:
                result.append(path[::-1])
                return

            for parent in parents[word]:
                path.append(parent)
                dfs(parent)
                path.pop()

        dfs(endWord)

        return result
