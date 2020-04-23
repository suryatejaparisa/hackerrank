"""Utopian Tree
--------------------------------------------------------------------------------------------------------------"""
k=int(input())

def a(i,c):
    if(c!=0):
        i+=1
        c=c-1
        b(i,c)
        
    else:
        print(i)
def b(i,c):
    if(c!=0):
        i*=2
        c=c-1
        a(i,c)
        
    else:
        print(i)

for j in range(k):
    i=0
    n=int(input())
    c=n+1
    a(i,c)
"""---------------------------------------------------------------------------------------------------------------------

with only adds and bitwise:

return ~(~1<<(n>>1)) << n%2;

There is a pattern on the height every year.

original height: 1

year 1 (2 cycles) : 1*2+1 = 3 
year 2 (4 cycles) : 3*2+1 = 7
year 3 (6 cycles) : 7*2+1 = 15
year 4 (8 cycles) : 15*2+1 = 31
year 5 (10 cycles) : 31*2+1 = 63

and you can notice the value in binary is like this

year 1 (2 cycles) : 1*2+1 = 3     ->      11 
year 2 (4 cycles) : 3*2+1 = 7     ->     111
year 3 (6 cycles) : 7*2+1 = 15    ->    1111
year 4 (8 cycles) : 15*2+1 = 31   ->   11111
year 5 (10 cycles) : 31*2+1 = 63  ->  111111


you can get the answer by putting 1 as much as (year + 1).
how to make this? shift 1 by (year + 1) and subtract 1.

straight forward bit calculation is this:

(1<<((N>>1)+1))-1
* N>>1 : divide N by 2 to get year
1 << (year+1) : if year is 5, it will make 1000000
-1 will make 1000000 to 111111.

if cycle is odd, that means the tree will be doubled again.

((1<<((N>>1)+1))-1) << n%2


This is another fomulation using NOT instead
~(~1<<(n>>1)) << n%2
"""
