from glob import*;p,=glob('/input/*');a,f,i=open(p).read().split(),open(f'/output/{p[7:-3]}.out','w'),1
while a[i:]:
 r,i=int(a[i]),i+2;w=len(a[i])+1;g='#'*w+'#'.join(a[i:i+r])+'#'*w;i+=r;e,n=g.index('E'),0;s=v={g.index('S')}
 while s and e not in s:n+=1;s={x+d for x in s for d in(1,-1,w,-w)if g[x+d]!='#'}-v;v|=s
 print(n*(e in s)or-1,file=f)