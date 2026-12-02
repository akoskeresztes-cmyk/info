#a masodik feladat
n=int(input())
for i in range(n,-1,-1):
    print("i=",i)
#harmadik feladat
N=int(input())
s=0
for i in range(0,2*N+1,2):
    print(i)
    if i%2==0:
        s=s+i
print(s)
#otos feladat
n=int(input())
a=0
for i in range(n):
    x=int(input())
    if x%2==0:
        a=a+i
        x=x+1
print("A paros szamok atlaga=",a/x)
#hatos feladat, egy szam osztoinak osszege
c=int(input())
Z=True
for oszto in range(1, c//2+1):
    if c%oszto==0:
        Z=False
if(Z==True):
    print("A szam prim")
else:
    print("A szam nem prim")
#Paratlan osztok szorzata
M=int(input())
Q=1
for oszto in range (1,M):
    if M%oszto==0 and oszto%2!=0:
        Q=Q*oszto
print(Q)