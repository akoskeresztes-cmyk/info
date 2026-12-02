#A harmas feladat:
a=int(input())
b=int(input())
c=int(input())
d=int(input())
s=0
if a>5 and a%2==0:
    s=s+a
if b>5 and b%2==0:
    s=s+b
if c>5 and c%2==0:
    s=s+c
if d>5 and d%2==0:
    s=s+d
print("Az osszeg:",s)

#A negyedik feladat:

A=int(input())
B=int(input())
C=int(input())
S=1
if A%2!=0 and A%7!=0:
    S=S*a
if B%2!=0 and B%7!=0:
    S=S*B
if C%2!=0 and C%7!=0:
    S=S*C
print("A szorzat:",S)

#A hetes feladat:

D=int(input())
E=int(input())
F=int(input())
Z=1
if D>=10 and D%2==0 and D<100:
    Z=Z*D
if E>=10 and E%2==0 and E<100:
    Z=Z*E
if F>=10 and F%2==0 and F<100:
    Z=Z*F
print("A szorzat:",Z)

#A nyolcas feladat:

h=int(input())
g=int(input())
j=int(input())
X=0
if h%2==0 and h%3==0:
    X=X+h
if g%2==0 and g%3==0:
    X=X+g
if j%2==0 and j%3==0:
    X=X+j
print(X)

#A hatos feladat

l=int(input())
m=int(input())
n=int(input())
o=int(input())
if l%3==0 or l%5==0:
    l=1
else:
    l=0
if m%3==0 or m%5==0:
    m=1
else:
    m=0
if n%3==0 or n%5==0:
    n=1
else:
    n=0
if o%3==0 or o%5==0:
    o=1
else:
    o=0
print(l+m+n+o)