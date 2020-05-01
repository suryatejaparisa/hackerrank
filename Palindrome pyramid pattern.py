"""Palindrome pyramid pattern
https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-palindrome-pyramid-pattern"""
n = int(input())
for i in range(1, n+1):
  for j in range(1, i+1):
    print(chr(64+j),end=" ")
  for k in range(i-1, 0, -1):
    print(chr(64+k),end=" ")
  print()


  
    