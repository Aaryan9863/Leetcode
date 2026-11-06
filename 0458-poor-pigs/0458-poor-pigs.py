class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        pigs=0
        per_pig=(minutesToTest//minutesToDie)+1
        while per_pig**pigs<buckets:
            pigs+=1
        return pigs