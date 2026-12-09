class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # For each original character, record all characters it may become.
        can_replace = {}
        for old, new in mappings:
            can_replace.setdefault(old, set()).add(new)

        m = len(sub)

        for start in range(len(s) - m + 1):
            for i, char in enumerate(sub):
                target = s[start + i]
                if target != char and target not in can_replace.get(char, set()):
                    break
            else:
                return True

        return False