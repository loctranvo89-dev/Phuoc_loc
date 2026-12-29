import json,sys,csv,datetime as dt,subprocess,hashlib
from pathlib import Path
import numpy as np
D=Path('docs')
VN=dt.timezone(dt.timedelta(hours=7))
week=dt.timedelta(days=7)
def save(path,obj):
 tmp=path.with_suffix('.tmp')
 tmp.write_text(json.dumps(obj,ensure_ascii=False),encoding='utf8')
 tmp.replace(path)
def read(p):return json.loads(p.read_text(encoding='utf8'))
def index():
 items=[]
 for f in sorted((D/'archive').glob('*.json'),reverse=True):
  item=read(f); c=D/f'comparison-{f.stem}.json'
  if c.exists():item['comparison']=read(c)
  items.append(item)
 save(D/'data.json',items)
def finish(state,model):
 day=dt.date.fromisoformat(model['date'])+week
 report=read(state/'report.json')
 assert report['total']==54*10**9 and len(report['slots'])==54
 rows=[];used=set()
 for i,r in enumerate(report['slots']):
  p=state/f'slot_{i}.bin'
  cnt=np.fromfile(p,dtype='<u8',offset=32)
  assert len(cnt)==10**r['digits'] and int(cnt.sum())==r['iterations']==10**9
  while True:
   v=int(cnt.argmax());num=str(v).zfill(r['digits'])
   if num not in used:break
   cnt[v]=0
  used.add(num)
  rows.append(dict(Dai=r['station'].replace('_',' '),Giai=r['prize'],Vi_tri=str(r['slot']),So_tham_khao=num,count=int(cnt[v])))
  r['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
 assert len(used)==54
 return dict(date=str(day),generated_at=dt.datetime.now(VN).isoformat(),iterations=report['total'],rows=rows,model=model,report=report)
def publish(now):
 if now.weekday()!=5 or now.hour<15:return False
 day=str(now.date()+dt.timedelta(days=1)); dest=D/'archive'/f'{day}.json'
 if dest.exists():return False
 obj=read(Path('pending.json'))
 assert obj['date']==day and len(obj['rows'])==54 and obj['iterations']==54*10**9
 obj['released_at']=now.isoformat()
 save(dest,obj);save(D/'forecast.json',obj);index()
 return True
def main():
 now=dt.datetime.now(VN)
 if now.weekday()==5 and now.hour>=15:
  publish(now);return
 last=now.date()-dt.timedelta(days=(now.weekday()+1)%7)
 if now.weekday()==6 and now.hour<19:return
 latest=dt.date.fromisoformat(max(r['Ngay'] for r in csv.DictReader(open('history.csv',encoding='utf-8-sig'))))
 assert latest<=last
 while latest<last:
  latest+=week
  subprocess.run([sys.executable,'update.py','--date',str(latest)],check=True)
 index()
 future=str(last+week)
 if Path('pending.json').exists() and read(Path('pending.json'))['date']==future:return
 subprocess.run([sys.executable,'fit.py'],check=True)
 state=Path('state')/future
 Path('logs').mkdir(exist_ok=True)
 with open(f'logs/{future}.csv','a') as log:
  subprocess.run([sys.executable,'run.py','--state',str(state)],check=True,stdout=log)
 save(Path('pending.json'),finish(state,read(Path('model.json'))))
if __name__=='__main__':main()
