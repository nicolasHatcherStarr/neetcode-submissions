from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        Get a list with the sorted version of each item at the same index. reference set to index in list. if the sort is equal to the referecence append to sublist. return sublist and append to main list. repeat.
        """
        
        groups = defaultdict(list)

        for word in strs:
            key = ''.join(sorted(word))
            groups[key].append(word)

        return list(groups.values())
    