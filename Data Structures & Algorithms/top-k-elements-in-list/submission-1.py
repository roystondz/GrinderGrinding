
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        # count.most_common(k) returns list of tuples (num, freq)
        return [num for num, freq in count.most_common(k)]