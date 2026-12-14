class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        results = []
        for num, frequency in counter.items():
            buckets[frequency].append(num)
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                if len(results) < k:
                    results.append(num)
        return results
