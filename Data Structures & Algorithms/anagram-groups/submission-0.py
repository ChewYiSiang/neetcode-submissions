class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final_list = []
        while strs:
            sub_list = []
            target = strs.pop()
            sub_list.append(target)
            for i in range(len(strs) - 1, -1, -1):
                word = strs[i]
                if len(word)==len(target) and sorted(word) == sorted(target):
                    sub_list.append(word)
                    strs.pop(i)
            final_list.append(sub_list)
            
        return final_list
            

        