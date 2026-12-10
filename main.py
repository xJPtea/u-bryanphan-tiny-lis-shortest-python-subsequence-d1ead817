import os
import bisect
n=os.listdir('/input')[0]
a=list(map(int,open('/input/'+n).read().split()))[1:]
o=open('/output/'+n[:-2]+'out','w')
while a:
 c,*a=a;b=[]
 for x in a[:c]:j=bisect.bisect_left(b,x);b[j:j+1]=x,
 a=a[c:];print(len(b),file=o)