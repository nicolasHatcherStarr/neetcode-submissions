class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        prev = 0
        sequence = 0
        groups = defaultdict(list)
        sequences = []
        for i in sorted(nums):
            key = i
            groups[key] = i
        for key in groups:
            current = key
            if current == prev + 1:
                sequence += 1
            else:
                sequences.append(sequence)
                sequence = 1
            sequences.append(sequence)
            prev = current
            print(sequence)
        if sequences == []:
            return 0
        return max(sequences)
        

