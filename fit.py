import csv,json,numpy as np
from scipy.optimize import minimize
from pathlib import Path
from collections import defaultdict
data=defaultdict(dict)
for r in csv.DictReader(open('history.csv',encoding='utf-8-sig')):
 key=(r['Dai'].replace(' ','_'),r['Giai'],r['Vi_tri'])
 assert key not in data[r['Ngay']]
 data[r['Ngay']][key]=r['Ket_qua']
days=sorted(data)
keys=sorted(data[days[-1]])
assert len(keys)==54 and all(sorted(d)==keys for d in data.values())
dims=[len(data[days[-1]][k]) for k in keys]
x=np.array([[int(c) if c!='-' else -1 for k,l in zip(keys,dims) for c in data[d][k].rjust(l,'-')] for d in days])
i=np.arange(x.shape[1]); h=np.zeros((len(i),10)); m=np.zeros((len(i),10,10)); scores=[]
for t in range(len(x)+1):
 if t>=len(x)-276:
  b=(h+100)/(h.sum(1,keepdims=True)+1000)
  c=m[i,x[t-1]]
  q=np.stack([np.full_like(b,.1),b,(c+10)/(c.sum(1,keepdims=True)+100)],-1)
  if t==len(x):break
  scores.append(q[i,x[t]])
 v=x[t]>=0
 h[i[v],x[t,v]]+=1
 if t:
  v &= x[t-1]>=0
  m[i[v],x[t-1,v],x[t,v]]+=1
a,b=np.split(np.array(scores),2)
loss=lambda w:-np.log(a@w).mean()
res=minimize(loss,[1,0,0],method='SLSQP',bounds=[(0,1)]*3,constraints={'type':'eq','fun':lambda w:w.sum()-1},options={'ftol':1e-13})
assert res.success
w=res.x/res.x.sum()
delta=-np.log(b@w).mean(1)-np.log(10)
# Require evidence on subsequent draws before preferring fitted probabilities.
use=w if delta.mean()+1.96*delta.std(ddof=1)/np.sqrt(len(delta))<0 else np.array([1.,0.,0.])
model=dict(date=days[-1],weeks=len(days),weights=w.tolist(),used=use.tolist(),loss=float(delta.mean()+np.log(10)),baseline=float(np.log(10)))
print(model)
Path('model.json').write_text(json.dumps(model))
with open('phuoc_loc_probabilities.txt','w') as f:
 j=0
 for k,l in zip(keys,dims):
  print(*k,l,*(q[j:j+l]@use).flatten(),days[-1],file=f);j+=l
