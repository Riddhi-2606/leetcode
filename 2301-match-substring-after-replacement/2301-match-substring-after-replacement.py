class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = {}

        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] != sub[j]:
                    if sub[j] not in mp or s[i + j] not in mp[sub[j]]:
                        match = False
                        break

            if match:
                return True

        return False