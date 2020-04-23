"""
Compress a string
https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-compress-a-string"""
s = list(input())
s.append("1")
a, c = [], 0
for i in range(len(s)-1):
    
    if s[i] == s[i+1]:
        c += 1
    else:
        a.append(s[i])
        a.append(c+1)
        c = 0
print("".join(map(str,a)))