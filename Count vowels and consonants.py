""" https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-count-vowels-and-consonants/submissions/code/1322979023
Count vowels and consonants"""

s =  input().lower()
v, c = 0, 0
for i in range(len(s)):
    if s[i] == "i" or s[i] == "e" or s[i] ==  "a" or s[i] == "o" or s[i] == "u":
        v += 1
    else:
        c += 1
print(v, c)