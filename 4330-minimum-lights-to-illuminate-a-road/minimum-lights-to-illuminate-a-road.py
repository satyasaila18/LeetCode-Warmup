
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        lit = [False] * n
        coverage = 0

        for i in range(n):
            coverage += diff[i]
            if coverage > 0:
                lit[i] = True

        ans = 0

        for i in range(n):
            if not lit[i]:
                pos = min(i + 1, n - 1)

                left = max(0, pos - 1)
                right = min(n - 1, pos + 1)

                for j in range(left, right + 1):
                    lit[j] = True

                ans += 1

        return ans
