def palindrome_partitioner(s: str) -> int:
    if not s:
        return 0
    cuts = [-1]
    for end in range(1, len(s) + 1):
        best = end - 1
        for start in range(end):
            part = s[start:end]
            if part == part[::-1] and cuts[start] + 1 < best:
                best = cuts[start] + 1
        cuts += [best]
    return cuts[-1]

print(palindrome_partitioner("aab"))  # Expected: 1
print(palindrome_partitioner("aba"))  # Expected: 0
print(palindrome_partitioner("abc"))  # Expected: 2
