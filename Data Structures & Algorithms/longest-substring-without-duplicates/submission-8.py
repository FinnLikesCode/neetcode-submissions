class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        else:

            dict = {}  # char: index

            longest = 1
            start_of_run = 0

            for index, s in enumerate(s):

                # have we seen s = x?
                if s in dict.keys():
                    if dict[s] < start_of_run:
                        pass
                    else:
                        start_of_run = dict[s]+1
                        dict[s] = index
                        continue

                
                dict[s] = index
                if index - start_of_run >= longest:
                    longest = index - start_of_run + 1
            
            return longest