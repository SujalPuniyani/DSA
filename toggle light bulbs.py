class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [0] * 101  # 1-based indexing for bulbs 1..100; index 0 stays 0
        for b in bulbs:
            state[b] ^= 1
        return [i for i in range(1, 101) if state[i]]
