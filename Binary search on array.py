"""Binary search on array
https://www.hackerrank.com/contests/smart-interviews-basic/challenges/si-basic-binary-search-on-array
"""


n, k = list(map(int,input().split())) 
a = list(map(int,input().split())) 

def b(m, n): 
    if m == n: 

        if a[n] == k: 

            print("true") 

        else: 

            print("false") 

    else: 

        if k < a[int((m+n)//2)]: 

            b(m, int((m+n)/2)) 

        elif k>a[int((m+n)//2)]: 

            b(int((m+n)//2)+1, n) 

        else: 

            print("true") 

             

b(0, n-1) 
