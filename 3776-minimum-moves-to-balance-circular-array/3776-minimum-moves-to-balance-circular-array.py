class Solution:
    def minMoves(self, balance: List[int]) -> int:
        size=len(balance)
        steps=0
        neg_index = -1
        neg_value = 0
        if sum(balance) < 0:
            return -1
        for i in range(size):
            if balance[i] < 0:
                neg_index = i
                neg_value = balance[i]
                break
        if neg_index == -1:
            return 0
        distance = 1
        while True:
            left_balance = balance[(neg_index - distance) % size]
            right_balance = balance[(neg_index + distance) % size]
            if neg_value + left_balance + right_balance >= 0:
                steps += distance * abs(neg_value)
                break
            else:
                steps += distance * (left_balance + right_balance)
                neg_value += (left_balance + right_balance)
                distance += 1
        return steps
        

        