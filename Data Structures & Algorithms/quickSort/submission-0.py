# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        s = 0
        e = len(pairs) - 1

        self.quickSortHelper(pairs, s, e)

        return pairs


    def quickSortHelper(self, pairs, s, e):
        if e - s + 1 <= 1:
            return

        j = self.partition(pairs, s, e)

        self.quickSortHelper(pairs, s, j-1)
        self.quickSortHelper(pairs, j+1, e)


    def partition(self, pairs, s, e):
        pivot = pairs[e] 
        j = s

        for i in range(s, e):
            if pairs[i].key < pivot.key:
                pairs[j],pairs[i] = pairs[i],pairs[j]
                j += 1
            
        pairs[j], pairs[e] = pairs[e], pairs[j]
        
        return j        

