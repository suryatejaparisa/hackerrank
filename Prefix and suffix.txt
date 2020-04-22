"""https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-prefix-and-suffix/problem
Prefix and suffix"""

s = list(input())
larg = -1
for i in range(len(s)-1):
    if s[ :i+1] == s[len(s)-1-i: ]:
            if i > larg:
                larg = i
print(larg+1)

        
