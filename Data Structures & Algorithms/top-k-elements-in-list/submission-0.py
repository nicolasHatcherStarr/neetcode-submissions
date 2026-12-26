class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        groups = defaultdict(int)


        for number in nums:
            groups[number] += 1
        sorted_keys = sorted(groups.keys(), key=lambda x: groups[x], reverse=True)
        return sorted_keys[:k]