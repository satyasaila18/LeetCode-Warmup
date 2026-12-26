class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res=set()
        for y in bulbs:
            if y in res:
                res.remove(y)
            else:
                res.add(y)
        return sorted(res)

        