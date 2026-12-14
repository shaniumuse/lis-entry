from glob import glob
from bisect import bisect
f,=glob('/input/*')
w=open(f.replace('in','out'),'w')
for r in open(f).read().split('\n')[2::2]:
 a=[]
 for v in map(int,r.split()):
  j=bisect(a,v-1);a[j:j+1]=v,
 print(len(a),file=w)
