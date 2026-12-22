# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        s = 0
        e = len(pairs) - 1

        self.mergeSortHelper(pairs, s, e)

        return pairs

    def mergeSortHelper(self, pairs, s, e):
        if e - s + 1 <= 1:
            return

        m = (s + e) // 2    

        self.mergeSortHelper(pairs, s, m)
        self.mergeSortHelper(pairs, m + 1, e)
        self.merge(pairs, s, m, e)


    def merge(self, pairs, s, m, e):
        Left = pairs[s:m+1]
        Right = pairs[m+1:e + 1]

        i = 0
        j = 0
        k = s

        while i < len(Left) and j < len(Right):
            if Left[i].key <= Right[j].key:
                pairs[k] = Left[i]
                i += 1
            else:
                pairs[k] = Right[j]
                j += 1

            k += 1

        while i < len(Left):
            pairs[k] = Left[i]
            i += 1
            k += 1

        while j < len(Right):
            pairs[k] = Right[j]
            j += 1
            k += 1



