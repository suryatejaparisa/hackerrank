"""
Rectangle pattern
https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-rectangle-pattern/problem"""
n = int(input())
for i in range(1, n+1):
    for j in range(n, 0, -1):
        if i != j:
            print(j, end="")
        else:
            print("*",end="")
    print()