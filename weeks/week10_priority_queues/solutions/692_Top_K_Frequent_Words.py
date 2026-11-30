import collections
import heapq

class Solution(object):
    def topKFrequent(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[str]
        """
        freq_word = collections.Counter(words)
        max_heap = []
        result = []

        for word, freq in freq_word.items():
          heapq.heappush(max_heap, (-freq, word))

        for i in range(k):
          freq, word = heapq.heappop(max_heap)
          result.append(word)

        return result