class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)

        for n in nums:
            res[n] += 1
        
        buckets = [[] for i in range(len(nums) + 1)]

        for n, c in res.items():
            buckets[c].append(n)
    
        res = [] 
        for i in range(len(buckets) -1, 0, -1):
            for n in buckets[i]:
                res.append(n)
                if len(res) == k:
                    return res
