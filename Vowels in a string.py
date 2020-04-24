""" Vowels in a string
https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-vowels-in-a-string/problem
"""
s, a, c = list(dict.fromkeys(input().lower())), [0]*26, 0
for i in range(len(s)):
  a[ord(s[i])-97] += 1
if a[0]>0:
    c += 1
if a[4]>0:
    c += 1
if a[8]>0:
    c += 1
if a[14]>0:
    c += 1
if a[20]>0:
    c += 1

if sum(a) == 0:
  print("No")
else:
  if sum(a)-c > 0:
    print("No")
  else:
    print("Yes")