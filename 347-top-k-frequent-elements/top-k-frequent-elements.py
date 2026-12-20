class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i] = 1

        arr = list(freq.keys())
        arr.sort(key = lambda x : freq[x], reverse=True)
        
        return arr[:k]
        