"""Print pyramid pattern
https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-print-pyramid-pattern/problem
"""
n = int(input())
for i in range(1,n+1):
  str = "*"*(2*i-1)
  print(str.center(2*n-1))