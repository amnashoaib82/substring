def all_substrings(s):
    n = len(s)
    result = []
    for i in range(1 << n):
        substring = ""
        for j in range(n):
            if i & (1 << j):
                substring += s[j]
        result.append(substring)
    return result

s = "abc"
substrings = all_substrings(s)
print(substrings)
