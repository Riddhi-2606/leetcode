
class Solution:
    def minimumBuckets(self, street: str) -> int:
        s = list(street)
        n = len(s)
        count = 0

        for i in range(n):
            if s[i] == 'H':

                # House is already served by left bucket
                if i > 0 and s[i - 1] == 'B':
                    continue

                # Place bucket on the right
                if i + 1 < n and s[i + 1] == '.':
                    s[i + 1] = 'B'
                    count += 1

                # Otherwise, place bucket on the left
                elif i > 0 and s[i - 1] == '.':
                    s[i - 1] = 'B'
                    count += 1

                # No empty space available
                else:
                    return -1

        return count
