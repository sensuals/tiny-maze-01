import glob,re
o=open((f:=glob.glob('/input/*')[0]).replace('in','out'),'w')
for g in re.split(' \d+\n',open(f).read())[1:]:
 c=g.find('\n')+1;g+='#'*c;d={g.index('S'):0};q=[*d]
 for x in q:
  for n in x-1,x+1,x-c,x+c:
   if n not in d and g[n]in'.E':d[n]=d[x]+1;q+=n,
 print(d.get(g.index('E'),-1),file=o)