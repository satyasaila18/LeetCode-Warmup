class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        memo = {}

        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0
            
            state = (i, j, diff)
            if state in memo:
                return memo[state]

            if i < n1 and s1[i].isdigit():
                val = 0
                for k in range(i, min(i + 3, n1)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        memo[state] = True
                        return True
                memo[state] = False
                return False

            if j < n2 and s2[j].isdigit():
                val = 0
                for k in range(j, min(j + 3, n2)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        memo[state] = True
                        return True
                memo[state] = False
                return False

            if diff > 0:
                if j < n2 and dfs(i, j + 1, diff - 1):
                    memo[state] = True
                    return True
            elif diff < 0:
                if i < n1 and dfs(i + 1, j, diff + 1):
                    memo[state] = True
                    return True
            else:
                if i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0):
                    memo[state] = True
                    return True

            memo[state] = False
            return False

        return dfs(0, 0, 0)
