
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                ans.append(True)
                continue

            valid = True

            for a, b in restrictions:
                pa = find(a)
                pb = find(b)

                if (pa == pu and pb == pv) or (pa == pv and pb == pu):
                    valid = False
                    break

            if valid:
                parent[pu] = pv
                ans.append(True)
            else:
                ans.append(False)

        return ans
