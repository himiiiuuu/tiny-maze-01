import glob;f,=glob.glob('/in*/*');a=open(f).read().split();o=open('/output/'+f[7:-2]+'out','w')
n=lambda:int(a.pop(0))
for _ in[0]*n():
 r,w=n(),n()+1;g='#'*w+'#'.join(a[:r])+'#'*w;a=a[r:];e,x=map(g.find,'ES');v={x:0};q=[x]
 for p in q:
  for y in(1,-1,w,-w):
   if g[z:=p+y]!='#'and z not in v:v[z]=v[p]+1;q+=z,
 print(v.get(e,-1),file=o)