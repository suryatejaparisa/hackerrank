"""Linear search on array

https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-linear-search-on-array/problem
"""

n, k = list(map(int,input().split()))
a = list(map(int,input().split()))
c = 0
for i in range(n):
    if a[i] == k:
        print(i)
        c += 1
if not(c):
    print("-1")
    
