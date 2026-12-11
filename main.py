import glob,bisect
p=glob.glob('/input/*')[0]
a=map(int,open(p).read().split())
n=next
f=open('/output/%s.out'%p[7:-3],'w')
for _ in[0]*n(a):
 t=[]
 for _ in[0]*n(a):
  j=bisect.bisect_left(t,x:=n(a));t[j:j+1]=x,
 print(len(t),file=f)
