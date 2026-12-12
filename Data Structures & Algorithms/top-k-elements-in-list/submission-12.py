class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}

        for num in nums:
            if num in freq_dict.keys():
                freq_dict[num] += 1
            else:
                freq_dict[num] = 1

        print(f"hi")

        seen = []
        for i in range(k):
            highest = -999
            highest_num = -999

            print("hi")
            
            for key, val in freq_dict.items():

                if key in seen:
                    continue

                if val > highest:
                    highest = val
                    highest_num = key
                
            seen.append(highest_num)

        return seen
            