"""Right-angled triangle pattern 2
https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-right-angled-triangle-pattern-2/problem
"""
n, c = int(input()), 0
a = [[0]*n for i in range(n)]
for i in range(n):
    for j in range(n):
        if j>=i:
            c += 1
            a[j][i] = c
        else:
            a[j][i] = ""

for i in range(n):
    for j in range(n):
        print(a[i][j],end=" ")
    print()