import bisect,glob
f=glob.glob('/input/*')[0]
w=open('/output/'+f[7:-2]+'out','w').write
a=map(int,open(f).read().split())
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):t[(j:=bisect.bisect_left(t,x)):j+1]=(x:=next(a)),
 w(f'{len(t)}\n')