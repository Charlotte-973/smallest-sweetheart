import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
K=lambda s:{w.lower()for w in W(s)if len(w)>2}
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
L=lambda s:[w.lower()for w in W(s)]
f=os.listdir('/input')[0]
n,m,h,g=json.load(open('/input/'+f,'rb')).values()
d={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[m]
q=K(g)
u=[x[6:]for x in h if x[:6]=='user: ']
o=[x[11:]for x in h if x[:11]=='companion: ']
r=[]
for l in u:
 if K(l)&q:
  for y in N(l):
   if y not in r:r.append(y)
s=n+', '+d+'! '+(('i remember '+' and '.join(r))if r else 'tell me more')
if o and L(s)==L(o[-1]):s+=' again'
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':s,'remember':['mentioned '+y for y in N(g)]})+'\n')
