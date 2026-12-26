import glob,os
T=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
S='M CM D CD C XC L XL X IX V IV I'.split()
def r(n):
 s=''
 for v,y in zip(T,S):
  while n>=v:s+=y;n-=v
 return s
D={r(n):n for n in range(1,4000)}
f=glob.glob('/input/*.in')[0]
os.makedirs('/output',exist_ok=True)
w=open('/output/'+f[7:-3]+'.out','w')
for l in open(f):
 t=l.strip()
 if t:
  if t.isdigit()and str(int(t))==t and 0<int(t)<4000:print(r(int(t)),file=w)
  elif t in D:print(D[t],file=w)
  else:print('INVALID',file=w)
