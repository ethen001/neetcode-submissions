class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strsMap = {}
        for s in strs:
            key = "".join(sorted(s))
            if key in strsMap:
                strsMap[key].append(s)
            else:
                strsMap[key] = [s]
        return list(strsMap.values())