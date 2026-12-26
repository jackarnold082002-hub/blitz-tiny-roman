import sys
V={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
T=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]
def r(n):
 s=''
 for v,y in T:
  while n>=v:s+=y;n-=v
 return s
for l in sys.stdin:
 t=l.strip()
 if not t:continue
 if t.isdigit()and str(int(t))==t and 1<=int(t)<=3999:print(r(int(t)))
 elif all(c in V for c in t):
  n=sum(-V[c]if i+1<len(t)and V[t[i+1]]>V[c]else V[c]for i,c in enumerate(t));print(n if 1<=n<=3999 and r(n)==t else'INVALID')
 else:print('INVALID')
