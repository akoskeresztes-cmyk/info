a=int(input())
b=int(input())
c=int(input())
s=0
if a % 5 == 0:
    s=s
else:
    s=s+a
if b % 5 == 0:
    s=s
else:
    s=s+b
if c % 5 == 0:
    s=s
else:
    s=s+c
print(s)
#Lehet igy is:
#if b%5 != 0
#vagy a teljes kijelentest negalni:
#if !(b%5==0)