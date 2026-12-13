from glob import*
t=open(f:=glob('/input/*')[0]).read().split()[1:]
w=open('/output/'+f[7:-2]+'out','w')
while t:
 r,c=map(int,t[:2]);t=t[2:];g='#'.join(t[:r])+'#'*-~c;t=t[r:];d={g.index('S'):0};q=[*d]
 for p in q:
  for i in-1,1,~c,-~c:
   if g[x:=p+i]!='#'and x not in d:d[x]=-~d[p];q+=x,
 print(d.get(g.index('E'),-1),file=w)