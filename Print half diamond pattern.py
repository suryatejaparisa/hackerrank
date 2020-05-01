"""https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-print-half-diamond-pattern/problem

Print half diamond pattern"""

n = int(input())
pat = [("*"*i).ljust(n) for i in range(1, n)]
print("\n".join(pat + [("*"*n)] + pat[::-1]))