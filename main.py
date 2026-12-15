import os,bisect
i=os.listdir('/input')[0];a=map(int,open('/input/'+i).read().split());o=''
for _ in range(next(a)):
 t=[]
 for x in[next(a)for _ in range(next(a))]:t[(j:=bisect.bisect_left(t,x)):j+1]=[x]
 o+=str(len(t))+'\n'
open('/output/'+i[:-2]+'out','w').write(o)
