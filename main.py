from glob import*
_,*t=open(f:=glob('/input/*')[0]).read().split()
w=open('/out'+f[3:-2]+'out','w')
while t:
 r,c=map(int,t[:2]);g='#'.join(t[2:2+r])+'##'*c;t=t[2+r:];d={g.index('S'):0};q=[*d]
 for p in q:
  for i in-1,1,~c,-~c:
   if g[x:=p+i]!='#'and x not in d:d[x]=-~d[p];q+=x,
 print(d.get(g.index('E'),-1),file=w)