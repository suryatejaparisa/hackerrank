"""Print multiplication table
https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-print-multiplication-table/problem"""
n = int(input())
for i in range(10):
    print("{} * {} = {}".format(n, i+1, n*(i+1)))